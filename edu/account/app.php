<?php
/**
 * Accounts for the education portal: login with a code by e-mail, saved progress and certificates.
 *
 * On the server this file is in ~/edu-account, outside every public folder, together with rules.json (made by
 * build.py), data.db (SQLite) and key (made here the first time). Each address has a small api.php that loads it.
 * There are no passwords. Codes, sessions and network addresses are only stored as keyed hashes.
 */
declare(strict_types=1);
error_reporting(E_ALL);
ini_set('display_errors', '0');
umask(0077);

const DAY = 86400;
const SESSION_DAYS = 180;
const CODE_MINUTES = 15;
const RENAME_DAYS = 7;          // how long a misspelled name on a certificate can be changed
const FORGET_YEARS = 3;         // accounts nobody has used for this long are deleted, certificates stay
const A32 = '0123456789abcdefghijklmnopqrstuv';

class Stop extends Exception
{
    public function __construct(public int $status, public string $error) { parent::__construct($error); }
}

function dev(): bool { return PHP_SAPI === 'cli-server' && str_ends_with(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''), '.localhost'); }
function folder(): string { return (dev() || PHP_SAPI === 'cli') && getenv('EDU_DATA') ? getenv('EDU_DATA') : __DIR__; }
function rules(): array { static $r = null; return $r ??= json_decode(file_get_contents(__DIR__ . '/rules.json'), true, 16, JSON_THROW_ON_ERROR); }

function db(): PDO
{
    static $db = null;
    if ($db) return $db;
    $db = new PDO('sqlite:' . folder() . '/data.db', null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
    $db->exec('PRAGMA busy_timeout = 8000; PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON; PRAGMA secure_delete = ON;
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, lang TEXT NOT NULL, created INTEGER NOT NULL, seen INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS codes(token TEXT PRIMARY KEY, email TEXT NOT NULL, code TEXT NOT NULL, expires INTEGER NOT NULL, tries INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, user INTEGER NOT NULL REFERENCES users ON DELETE CASCADE, seen INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS progress(user INTEGER NOT NULL REFERENCES users ON DELETE CASCADE, course TEXT NOT NULL, bits TEXT NOT NULL, PRIMARY KEY(user, course));
        CREATE TABLE IF NOT EXISTS certs(no TEXT PRIMARY KEY, user INTEGER REFERENCES users ON DELETE SET NULL, course TEXT NOT NULL, name TEXT NOT NULL, issued INTEGER NOT NULL, facts TEXT NOT NULL, UNIQUE(user, course));
        CREATE TABLE IF NOT EXISTS hits(what TEXT NOT NULL, at INTEGER NOT NULL);
        CREATE INDEX IF NOT EXISTS hits_what ON hits(what, at)');
    return $db;
}
function q(string $sql, ...$a): PDOStatement { $s = db()->prepare($sql); $s->execute($a); return $s; }

function secret(): string
{
    static $k = null;
    if ($k) return $k;
    $f = folder() . '/key';
    if (!is_file($f) && ($h = @fopen($f, 'x'))) { fwrite($h, bin2hex(random_bytes(32))); fclose($h); }
    $k = trim((string) file_get_contents($f));
    if (strlen($k) !== 64) throw new RuntimeException('The key file is damaged');
    return $k;
}
function mark(string $kind, string $v): string { return hash_hmac('sha256', "$kind:$v", secret()); }

/** Stops when something has happened too often. */
function limit(string $what, int $max, int $seconds, bool $count = true): void
{
    $n = (int) q('SELECT count(*) FROM hits WHERE what = ? AND at > ?', $what, time() - $seconds)->fetchColumn();
    if ($n >= $max) throw new Stop(429, 'limit');
    if ($count) q('INSERT INTO hits VALUES(?, ?)', $what, time());
}
function visitor(): string { return mark('ip', $_SERVER['HTTP_CF_CONNECTING_IP'] ?? $_SERVER['REMOTE_ADDR'] ?? ''); }

/** Once a day: forget what is no longer needed, and keep a copy for each weekday. */
function daily(): void
{
    $f = folder() . '/daily';
    if (is_file($f) && filemtime($f) > time() - DAY) return;
    touch($f); clearstatcache();
    q('DELETE FROM hits WHERE at < ?', time() - DAY);
    q('DELETE FROM codes WHERE expires < ?', time());
    q('DELETE FROM sessions WHERE seen < ?', time() - SESSION_DAYS * DAY);
    q('DELETE FROM users WHERE seen < ?', time() - FORGET_YEARS * 365 * DAY);
    db()->query('PRAGMA wal_checkpoint(TRUNCATE)')->fetchAll();     // everything is in the main file now
    db()->exec('BEGIN IMMEDIATE');                                  // and nobody writes while it is copied
    try { copy(folder() . '/data.db', folder() . '/copy-' . date('N') . '.db'); } finally { db()->exec('COMMIT'); }
}

/* ---- cookies and sessions ---- */
function site(): string
{
    if (!preg_match('/^(?:[a-z]+\.)?(edu\.(?:salmanyahya\.com|localhost))(?::\d+)?$/', $_SERVER['HTTP_HOST'] ?? '', $m) || (str_ends_with($m[1], 'localhost') && !dev())) throw new Stop(400, 'host');
    return $m[1];
}
function bake(string $name, string $value, int $days, bool $hidden): void
{
    setcookie($name, $value, ['expires' => $days ? time() + $days * DAY : 1, 'path' => '/', 'domain' => site(), 'secure' => !dev(), 'httponly' => $hidden, 'samesite' => 'Lax']);
}
function leave(): void { bake('edu_s', '', 0, true); bake('edu_in', '', 0, false); }
function user(): array
{
    $t = $_COOKIE['edu_s'] ?? ''; $h = is_string($t) && $t !== '' ? mark('session', $t) : '';
    $u = $h ? q('SELECT u.*, s.seen AS last FROM sessions s JOIN users u ON u.id = s.user WHERE s.token = ? AND s.seen > ?', $h, time() - SESSION_DAYS * DAY)->fetch() : null;
    if (!$u) { leave(); throw new Stop(401, 'login'); }
    if ($u['last'] < time() - DAY) {
        q('UPDATE sessions SET seen = ? WHERE token = ?', time(), $h); q('UPDATE users SET seen = ? WHERE id = ?', time(), $u['id']);
        bake('edu_s', $t, SESSION_DAYS, true); if (isset($_COOKIE['edu_in'])) bake('edu_in', '1', SESSION_DAYS, false);
    }
    return $u;
}

/* ---- progress: one bit for each lesson, five in every character, as in edu.js ---- */
function either(string $a, string $b): string
{
    $o = '';
    for ($i = 0, $n = max(strlen($a), strlen($b)); $i < $n; $i++) $o .= A32[(int) strpos(A32, $a[$i] ?? '0') | (int) strpos(A32, $b[$i] ?? '0')];
    return rtrim($o, '0');
}
function has(string $have, string $need): bool
{
    for ($i = 0; $i < strlen($need); $i++) { $n = (int) strpos(A32, $need[$i]); if (((int) strpos(A32, $have[$i] ?? '0') & $n) !== $n) return false; }
    return true;
}
function progress(int $user): array { return q('SELECT course, bits FROM progress WHERE user = ?', $user)->fetchAll(PDO::FETCH_KEY_PAIR); }
function add(int $user, mixed $new): void
{
    if (!is_array($new)) throw new Stop(400, 'data');
    db()->exec('BEGIN IMMEDIATE');
    try {
        $old = progress($user);
        foreach ($new as $c => $bits) {
            $size = rules()['size'][$c] ?? 0;
            if (!is_string($bits) || !$size || strlen($bits) > (int) ceil($size / 5) || strspn($bits, A32) !== strlen($bits)) continue;
            $sum = either($old[$c] ?? '', $bits);
            if ($sum !== ($old[$c] ?? '')) q('INSERT OR REPLACE INTO progress VALUES(?, ?, ?)', $user, $c, $sum);
        }
        db()->exec('COMMIT');
    } catch (Throwable $e) { db()->exec('ROLLBACK'); throw $e; }
}

/* ---- certificates ---- */
function certificates(int $user): array { return q('SELECT no, course, name, issued FROM certs WHERE user = ? ORDER BY issued', $user)->fetchAll(); }
function certificate(array $u, array $in): array
{
    $c = $in['course'] ?? ''; $r = is_string($c) ? rules()['courses'][$c] ?? null : null; $name = $in['name'] ?? '';
    if (!$r) throw new Stop(400, 'data');
    $name = is_string($name) ? trim(preg_replace('/\s+/u', ' ', $name) ?? '') : '';
    if (!preg_match("/^\\p{L}[\\p{L}\\p{M} .'’-]{1,79}$/u", $name)) throw new Stop(400, 'name');
    if (!has(progress($u['id'])[$c] ?? '', $r['need'])) throw new Stop(403, 'unfinished');
    $old = q('SELECT * FROM certs WHERE user = ? AND course = ?', $u['id'], $c)->fetch();
    if ($old) {
        if ($old['name'] !== $name) {
            if ($old['issued'] < time() - RENAME_DAYS * DAY) throw new Stop(409, 'late');
            q('UPDATE certs SET name = ? WHERE no = ?', $name, $old['no']);
        }
        return ['no' => $old['no']];
    }
    $abc = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ'; $s = '';   // no 0, O, 1 or I
    for ($i = 0; $i < 10; $i++) $s .= $abc[random_int(0, 31)];
    $no = 'EDU-' . substr($s, 0, 5) . '-' . substr($s, 5); unset($r['need']);
    q('INSERT INTO certs VALUES(?, ?, ?, ?, ?, ?)', $no, $u['id'], $c, $name, time(), json_encode($r, JSON_UNESCAPED_UNICODE));
    return ['no' => $no];
}
function show(mixed $no): array
{
    limit('look:' . visitor(), 60, 3600, false);
    $c = is_string($no) && preg_match('/^EDU-[2-9A-Z]{5}-[2-9A-Z]{5}$/', $no) ? q('SELECT no, course, name, issued, facts FROM certs WHERE no = ?', $no)->fetch() : null;
    if (!$c) { limit('look:' . visitor(), 60, 3600); throw new Stop(404, 'unknown'); }
    $c['facts'] = json_decode($c['facts'], true);
    return $c;
}

/* ---- login ---- */
function human(mixed $token): bool
{
    if (dev()) return $token === 'dev';
    require_once dirname(__DIR__) . '/public_html/api/mail.php';   // the mail and robot check of the contact form
    return passesTurnstile($token, 'account', ['edu.salmanyahya.com']);
}
function code_mail(string $to, string $code, string $lang): bool
{
    $sv = $lang === 'sv'; $nice = substr($code, 0, 3) . ' ' . substr($code, 3); $min = CODE_MINUTES;
    $title = $sv ? 'Din inloggningskod' : 'Your login code';
    $text = $sv
        ? "<p style=\"margin:0 0 18px;\">Skriv koden på sidan där du loggar in. Den gäller i {$min} minuter.</p><p style=\"margin:0 0 22px;font-size:40px;font-weight:bold;letter-spacing:4px;\">{$nice}</p><p style=\"margin:0;\">Var det inte du? Då behöver du inte göra något. Lämna aldrig ut koden till någon annan.</p>"
        : "<p style=\"margin:0 0 18px;\">Type the code on the page where you log in. It works for {$min} minutes.</p><p style=\"margin:0 0 22px;font-size:40px;font-weight:bold;letter-spacing:4px;\">{$nice}</p><p style=\"margin:0;\">Was it not you? Then you do not need to do anything. Never give the code to anybody else.</p>";
    if (dev()) return file_put_contents(folder() . '/dev-mail.json', json_encode([$to, $code, $lang])) !== false;
    return sendEmailSMTP(smtpConfig(), $to, "$title: $nice", emailLayout($lang, $title, $text), null, true);
}
function ask(array $in, string $lang): array
{
    $email = is_string($in['email'] ?? null) ? strtolower(trim($in['email'])) : '';
    if (strlen($email) > 200 || !filter_var($email, FILTER_VALIDATE_EMAIL)) throw new Stop(400, 'email');
    if (!human($in['human'] ?? null)) throw new Stop(403, 'human');
    limit('ask:' . visitor(), 60, 3600);              // a whole class can sit behind one address
    limit('mail:' . mark('mail', $email), 5, 3600);
    limit('mail', 200, 3600);
    $token = bin2hex(random_bytes(16)); $code = str_pad((string) random_int(0, 999999), 6, '0', STR_PAD_LEFT);
    q('INSERT INTO codes(token, email, code, expires) VALUES(?, ?, ?, ?)', mark('ask', $token), $email, mark('code', "$token:$code"), time() + CODE_MINUTES * 60);
    if (!code_mail($email, $code, $lang)) throw new Stop(502, 'mail');
    return ['token' => $token];
}
/** The answer says that somebody is new only after the right code, so nobody can find out who has an account. */
function login(array $in, string $lang): array
{
    $token = is_string($in['token'] ?? null) ? $in['token'] : ''; $code = is_string($in['code'] ?? null) ? preg_replace('/\D/', '', $in['code']) : ''; $h = mark('ask', $token);
    if (!q('UPDATE codes SET tries = tries + 1 WHERE token = ? AND tries < 5 AND expires > ?', $h, time())->rowCount()) throw new Stop(403, 'old');
    $row = q('SELECT * FROM codes WHERE token = ?', $h)->fetch();
    if (!hash_equals($row['code'], mark('code', "$token:$code"))) throw new Stop(403, $row['tries'] < 5 ? 'code' : 'old');
    $u = q('SELECT * FROM users WHERE email = ?', $row['email'])->fetch();
    if (!$u && ($in['agree'] ?? false) !== true) return ['new' => true];
    if (!q('DELETE FROM codes WHERE token = ?', $h)->rowCount()) throw new Stop(403, 'old');   // a code works once
    if (!$u) { q('INSERT OR IGNORE INTO users(email, lang, created, seen) VALUES(?, ?, ?, ?)', $row['email'], $lang, time(), time()); $u = q('SELECT * FROM users WHERE email = ?', $row['email'])->fetch(); }
    $s = bin2hex(random_bytes(32)); q('INSERT INTO sessions VALUES(?, ?, ?)', mark('session', $s), $u['id'], time());
    q('UPDATE users SET seen = ?, lang = ? WHERE id = ?', time(), $lang, $u['id']);
    bake('edu_s', $s, SESSION_DAYS, true);
    return about($u);
}
function about(array $u): array { return ['email' => $u['email'], 'progress' => (object) progress($u['id']), 'certs' => certificates($u['id'])]; }

/** Removes everything about a person, also from the safety copies. */
function erase(PDO $db, string $email): void
{
    $db->exec('PRAGMA busy_timeout = 8000; PRAGMA foreign_keys = ON; PRAGMA secure_delete = ON');
    foreach (['DELETE FROM certs WHERE user = (SELECT id FROM users WHERE email = ?)', 'DELETE FROM codes WHERE email = ?', 'DELETE FROM users WHERE email = ?'] as $sql) $db->prepare($sql)->execute([$email]);
}

function run(string $do, array $in): array
{
    $lang = ($in['lang'] ?? '') === 'sv' ? 'sv' : 'en';
    switch ($do) {
        case 'ask': return ask($in, $lang);
        case 'login': return login($in, $lang);
        case 'me': return about(user());
        case 'sync': $u = user(); add($u['id'], $in['progress'] ?? []); if (!isset($_COOKIE['edu_in'])) bake('edu_in', '1', SESSION_DAYS, false); return ['progress' => (object) progress($u['id'])];
        case 'cert': return certificate(user(), $in);
        case 'data': $u = user(); return ['email' => $u['email'], 'language' => $u['lang'], 'created' => date('c', $u['created']), 'last_seen' => date('c', $u['seen']), 'logins' => (int) q('SELECT count(*) FROM sessions WHERE user = ?', $u['id'])->fetchColumn(), 'progress' => (object) progress($u['id']), 'certificates' => array_map(fn($c) => ['issued' => date('c', $c['issued'])] + $c, certificates($u['id']))];
        case 'logout': q('DELETE FROM sessions WHERE token = ?', mark('session', (string) ($_COOKIE['edu_s'] ?? ''))); leave(); return ['ok' => true];
        case 'delete': $u = user(); if (($in['sure'] ?? false) !== true) throw new Stop(400, 'data');
            erase(db(), $u['email']); foreach (glob(folder() . '/copy-*.db') as $f) erase(new PDO("sqlite:$f", null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]), $u['email']);
            leave(); return ['ok' => true];
    }
    throw new Stop(400, 'data');
}

function serve(): void
{
    header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store, private'); header('X-Content-Type-Options: nosniff'); header('X-Robots-Tag: noindex');
    try {
        site();
        if ($_SERVER['REQUEST_METHOD'] === 'GET' && isset($_GET['cert'])) $out = show($_GET['cert']);
        else {
            if ($_SERVER['REQUEST_METHOD'] !== 'POST') throw new Stop(405, 'data');
            // only our own pages may ask: other sites cannot send this type or this origin
            if (preg_replace('#^https?://#', '', $_SERVER['HTTP_ORIGIN'] ?? '') !== $_SERVER['HTTP_HOST'] || !str_starts_with($_SERVER['CONTENT_TYPE'] ?? '', 'application/json')) throw new Stop(403, 'origin');
            $in = json_decode(file_get_contents('php://input', false, null, 0, 20000), true, 6);
            if (!is_array($in) || !is_string($in['do'] ?? null)) throw new Stop(400, 'data');
            $out = run($in['do'], $in);
        }
        echo json_encode($out, JSON_UNESCAPED_UNICODE);
        if (function_exists('fastcgi_finish_request')) fastcgi_finish_request();
        try { daily(); } catch (Throwable $e) { error_log('edu-account daily: ' . $e->getMessage()); }
    } catch (Stop $e) { http_response_code($e->status); echo json_encode(['error' => $e->error]); }
    catch (Throwable $e) { error_log('edu-account: ' . $e->getMessage()); http_response_code(500); echo json_encode(['error' => 'server']); }
}

if (PHP_SAPI !== 'cli') {
    ini_set('log_errors', '1');
    if (!dev()) { ini_set('error_log', __DIR__ . '/errors.log'); }
    serve();
}
