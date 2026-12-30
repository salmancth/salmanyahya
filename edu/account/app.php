<?php
/**
 * Accounts for the education portal: login with a code by e-mail, saved progress, profile, final exams and certificates.
 *
 * On the server this file is in ~/edu-account, outside every public folder, together with rules.json (made by
 * build.py), exam.json (the exam questions, never in git), data.db (SQLite) and key (made here the first time). Each address has a small api.php that loads it.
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
const EXAM_MINUTES = 40;
const EXAM_EACH = 5;            // questions from each of the four levels
const EXAM_PASS = 16;           // of 20
const EXAM_WAIT = 86400;        // seconds until the next attempt
const REMIND_GAP = 5 * DAY;      // never two reminders closer than this, also when the weekday is changed
const REMIND_REST = 60;         // days without a visit until the reminders rest
const AGE = 13;                 // from this age you can agree to an account yourself in Sweden
const PHOTO = 320;              // pixels on each side
const A32 = '0123456789abcdefghijklmnopqrstuv';

class Stop extends Exception
{
    public function __construct(public int $status, public string $error, public array $more = []) { parent::__construct($error); }
}

function dev(): bool { return PHP_SAPI === 'cli-server' && str_ends_with(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''), '.localhost'); }
function folder(): string { return (dev() || PHP_SAPI === 'cli') && getenv('EDU_DATA') ? getenv('EDU_DATA') : __DIR__; }
function rules(): array { static $r = null; return $r ??= json_decode(file_get_contents(__DIR__ . '/rules.json'), true, 16, JSON_THROW_ON_ERROR); }

function questions(): array { static $q = null; $f = (dev() || PHP_SAPI === 'cli') && getenv('EDU_EXAM') ? getenv('EDU_EXAM') : __DIR__ . '/exam.json'; return $q ??= is_file($f) ? json_decode(file_get_contents($f), true, 16, JSON_THROW_ON_ERROR) : []; }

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
        CREATE TABLE IF NOT EXISTS profiles(user INTEGER PRIMARY KEY REFERENCES users ON DELETE CASCADE, data TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS photos(user INTEGER PRIMARY KEY REFERENCES users ON DELETE CASCADE, jpg BLOB NOT NULL, at INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS days(user INTEGER NOT NULL REFERENCES users ON DELETE CASCADE, day INTEGER NOT NULL, PRIMARY KEY(user, day));
        CREATE TABLE IF NOT EXISTS exams(id INTEGER PRIMARY KEY, user INTEGER NOT NULL REFERENCES users ON DELETE CASCADE, course TEXT NOT NULL, started INTEGER NOT NULL, asked TEXT NOT NULL, done INTEGER, score INTEGER, passed INTEGER NOT NULL DEFAULT 0);
        CREATE INDEX IF NOT EXISTS exams_user ON exams(user, course);
        CREATE TABLE IF NOT EXISTS reminders(user INTEGER PRIMARY KEY REFERENCES users ON DELETE CASCADE, day INTEGER NOT NULL, lang TEXT NOT NULL, sent INTEGER NOT NULL DEFAULT 0);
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
    q('DELETE FROM days WHERE day < ?', intdiv(time(), DAY) - 60);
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
    $old = q('SELECT * FROM certs WHERE user = ? AND course = ?', $u['id'], $c)->fetch();
    if ($old) {
        if ($old['name'] !== $name) {
            if ($old['issued'] < time() - RENAME_DAYS * DAY) throw new Stop(409, 'late');
            q('UPDATE certs SET name = ? WHERE no = ?', $name, $old['no']);
        }
        return ['no' => $old['no']];
    }
    $big = ready($u['id'], $c); $e = q('SELECT score, done FROM exams WHERE user = ? AND course = ? AND passed = 1', $u['id'], $c)->fetch();
    if (!$e) throw new Stop(403, 'exam');
    $abc = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ'; $s = '';   // no 0, O, 1 or I
    for ($i = 0; $i < 10; $i++) $s .= $abc[random_int(0, 31)];
    $no = 'EDU-' . substr($s, 0, 5) . '-' . substr($s, 5); unset($r['need'], $r['cases'], $r['steps']); $r['project'] = $big; $r['exam'] = ['score' => $e['score'], 'of' => 4 * EXAM_EACH, 'date' => $e['done']];
    q('INSERT INTO certs VALUES(?, ?, ?, ?, ?, ?)', $no, $u['id'], $c, $name, time(), json_encode($r, JSON_UNESCAPED_UNICODE));
    return ['no' => $no];
}
/** The name of the big project that is done. Stops if the lessons, the level tests or a big project are missing. */
function ready(int $user, string $c): array
{
    $p = progress($user); $r = rules()['courses'][$c];
    if (!has($p[$c] ?? '', $r['need'])) throw new Stop(403, 'unfinished');
    foreach ($r['cases'] as $x) if (has($p[$x['key']] ?? '', $x['need'])) return $x['title'];
    throw new Stop(403, 'project');
}

/* ---- the final exam: drawn and marked here, so that the answers are never in the browser ---- */
function exams(int $user): array
{
    $out = [];
    foreach (q('SELECT * FROM exams WHERE user = ? ORDER BY id', $user)->fetchAll() as $e) {
        if (!empty($out[$e['course']]['passed'])) continue;
        $open = !$e['done'] && $e['started'] + EXAM_MINUTES * 60 > time();
        $out[$e['course']] = ['passed' => (bool) $e['passed'], 'score' => $e['score'], 'open' => $open, 'next' => $e['passed'] || $open ? 0 : $e['started'] + EXAM_WAIT];
    }
    return $out;
}
function exam(array $u, array $in, string $lang): array
{
    $c = $in['course'] ?? ''; $bank = is_string($c) ? questions()[$c] ?? null : null;
    if (!$bank) throw new Stop(400, 'data');
    ready($u['id'], $c); db()->exec('BEGIN IMMEDIATE');
    try {
        $now = exams($u['id'])[$c] ?? null;
        if ($now && $now['passed']) throw new Stop(409, 'passed');
        if ($now && $now['next'] > time()) throw new Stop(409, 'rest', ['next' => $now['next']]);
        if ($now && $now['open']) $e = q('SELECT * FROM exams WHERE user = ? AND course = ? ORDER BY id DESC', $u['id'], $c)->fetch();
        else {
            // questions this person has met before come last, so that a new attempt is mostly new
            $met = []; foreach (q('SELECT asked FROM exams WHERE user = ? AND course = ?', $u['id'], $c)->fetchAll(PDO::FETCH_COLUMN) as $a) foreach (json_decode($a, true) as $x) $met[$x[0]] = ($met[$x[0]] ?? 0) + 1;
            $asked = [];
            for ($l = 1; $l <= 4; $l++) {
                $ids = array_keys(array_filter($bank, fn($x) => $x['l'] === $l)); shuffle($ids); usort($ids, fn($a, $b) => ($met[$a] ?? 0) <=> ($met[$b] ?? 0));
                foreach (array_slice($ids, 0, EXAM_EACH) as $i) { $o = range(0, count($bank[$i]['o']) - 1); shuffle($o); $asked[] = [$i, $o]; }
            }
            q('INSERT INTO exams(user, course, started, asked) VALUES(?, ?, ?, ?)', $u['id'], $c, time(), json_encode($asked));
            $e = ['id' => (int) db()->lastInsertId(), 'started' => time(), 'asked' => json_encode($asked)];
        }
        db()->exec('COMMIT');
    } catch (Throwable $x) { db()->exec('ROLLBACK'); throw $x; }
    $say = fn($t) => is_array($t) ? $t[$lang === 'sv' ? 1 : 0] : $t;
    return ['id' => $e['id'], 'left' => $e['started'] + EXAM_MINUTES * 60 - time(), 'questions' => array_map(fn($x) => ['q' => $say($bank[$x[0]]['q']), 'o' => array_map(fn($k) => $say($bank[$x[0]]['o'][$k]), $x[1])], json_decode($e['asked'], true))];
}
/** Marks an exam. The answer says which lessons to read again, but not which question was wrong. */
function hand_in(array $u, array $in): array
{
    $e = q('SELECT * FROM exams WHERE id = ? AND user = ? AND done IS NULL', is_int($in['id'] ?? null) ? $in['id'] : 0, $u['id'])->fetch();
    if (!$e) throw new Stop(404, 'data');
    if ($e['started'] + EXAM_MINUTES * 60 + 90 < time()) throw new Stop(409, 'time');
    $bank = questions()[$e['course']]; $given = is_array($in['answers'] ?? null) ? $in['answers'] : []; $score = 0; $levels = [1 => 0, 0, 0, 0]; $read = [];
    foreach (json_decode($e['asked'], true) as $n => [$i, $order]) {   // the right answer is always number 0 in the file
        $a = $given[$n] ?? null; $x = $bank[$i];
        if (is_int($a) && ($order[$a] ?? null) === 0) { $score++; $levels[$x['l']]++; } else $read[$x['u']] = true;
    }
    $pass = $score >= EXAM_PASS;
    if (!q('UPDATE exams SET done = ?, score = ?, passed = ? WHERE id = ? AND done IS NULL', time(), $score, (int) $pass, $e['id'])->rowCount()) throw new Stop(409, 'data');
    $read = array_keys($read); sort($read);
    return ['passed' => $pass, 'score' => $score, 'of' => 4 * EXAM_EACH, 'need' => EXAM_PASS, 'levels' => array_values($levels), 'each' => EXAM_EACH, 'read' => $read, 'next' => $pass ? 0 : $e['started'] + EXAM_WAIT];
}

/* ---- profile: everything is optional and only seen by the person ---- */
function profile(int $user): array { return json_decode(q('SELECT data FROM profiles WHERE user = ?', $user)->fetchColumn() ?: '{}', true); }
function save_profile(array $u, mixed $in): array
{
    if (!is_array($in)) throw new Stop(400, 'data');
    $wrong = fn(string $f) => throw new Stop(400, 'field', ['field' => $f]); $out = [];
    $text = function (string $f, int $max, string $rx) use ($in, $wrong): string {
        $v = $in[$f] ?? ''; if (!is_string($v)) $wrong($f);
        $v = trim(preg_replace('/\s+/u', ' ', $v) ?? ''); if ($v !== '' && (mb_strlen($v) > $max || !preg_match($rx, $v))) $wrong($f);
        return $v;
    };
    $out['name'] = $text('name', 80, "/^\\p{L}[\\p{L}\\p{M} .'’-]+$/u");
    $out['phone'] = $text('phone', 24, '/^\+?[\d ()\/.-]{6,}$/');
    $out['city'] = $text('city', 60, "/^\\p{L}[\\p{L}\\p{M} .'’()\/-]*$/u");
    $out['country'] = $text('country', 2, '/^[A-Z]{2}$/');
    $out['born'] = $text('born', 10, '/^\d{4}-\d\d-\d\d$/');
    if ($out['born'] !== '') {
        [$y, $m, $d] = array_map('intval', explode('-', $out['born']));
        if (!checkdate($m, $d, $y) || $y < 1900 || $out['born'] > date('Y-m-d')) $wrong('born');
        if ($out['born'] > date('Y-m-d', strtotime('-' . AGE . ' years'))) throw new Stop(400, 'young', ['field' => 'born']);
    }
    $out['work'] = $text('work', 10, '/^(school|study|job|seek|other)$/');
    $out['place'] = $text('place', 80, '/^[^<>\p{C}]+$/u');
    $out['aim'] = $text('aim', 200, '/^[^<>\p{C}]+$/u');
    $g = $in['goal'] ?? 3; if (!is_int($g) || $g < 1 || $g > 7) $wrong('goal');
    $out = array_filter($out, fn($v) => $v !== '') + ['goal' => $g];
    q('INSERT OR REPLACE INTO profiles VALUES(?, ?)', $u['id'], json_encode($out, JSON_UNESCAPED_UNICODE));
    return ['profile' => $out];
}
/** The picture is drawn again here, so nothing hidden in the file (place, camera, code) is kept. */
function save_photo(array $u, mixed $data): array
{
    if ($data === null) { q('DELETE FROM photos WHERE user = ?', $u['id']); return ['photo' => 0]; }
    $raw = is_string($data) ? base64_decode($data, true) : false; $size = $raw ? @getimagesizefromstring($raw) : false;
    if (!$size || !in_array($size[2], [IMAGETYPE_JPEG, IMAGETYPE_PNG, IMAGETYPE_WEBP], true) || min($size[0], $size[1]) < 40 || max($size[0], $size[1]) > 2000) throw new Stop(400, 'photo');
    $from = @imagecreatefromstring($raw); if (!$from) throw new Stop(400, 'photo');
    $s = min($size[0], $size[1]); $to = imagecreatetruecolor(PHOTO, PHOTO); imagefill($to, 0, 0, imagecolorallocate($to, 255, 255, 255));
    imagecopyresampled($to, $from, 0, 0, intdiv($size[0] - $s, 2), intdiv($size[1] - $s, 2), PHOTO, PHOTO, $s, $s);
    ob_start(); imagejpeg($to, null, 85); $jpg = ob_get_clean();
    $st = db()->prepare('INSERT OR REPLACE INTO photos VALUES(?, ?, ?)'); $st->bindValue(1, $u['id'], PDO::PARAM_INT); $st->bindValue(2, $jpg, PDO::PARAM_LOB); $st->bindValue(3, time(), PDO::PARAM_INT); $st->execute();
    return ['photo' => time()];
}
function photo_at(int $user): int { return (int) q('SELECT at FROM photos WHERE user = ?', $user)->fetchColumn(); }

/* ---- days with something done, for the weekly goal ---- */
function days(int $user): array { return array_map('intval', q('SELECT day FROM days WHERE user = ? AND day > ? ORDER BY day', $user, intdiv(time(), DAY) - 28)->fetchAll(PDO::FETCH_COLUMN)); }
function add_days(int $user, mixed $new): void
{
    $today = intdiv(time(), DAY);
    foreach (array_slice(is_array($new) ? $new : [], 0, 30) as $d) if (is_int($d) && $d > $today - 28 && $d <= $today + 1) q('INSERT OR IGNORE INTO days VALUES(?, ?)', $user, $d);
}

/* ---- the weekly reminder: only for those who choose it. day is 1 (Monday) to 7, and 0 is off ---- */
function remind_day(int $user): int { return (int) q('SELECT day FROM reminders WHERE user = ?', $user)->fetchColumn(); }
function set_reminder(array $u, mixed $day, string $lang): array
{
    if (!is_int($day) || $day < 0 || $day > 7) throw new Stop(400, 'data');
    q('INSERT INTO reminders(user, day, lang) VALUES(?, ?, ?) ON CONFLICT(user) DO UPDATE SET day = excluded.day, lang = excluded.lang', $u['id'], $day, $lang);
    return ['remind' => $day];
}
/** The link in the e-mail can only turn the reminder off, so it works without logging in. */
function stop_mark(int $id, int $created): string { return $id . '-' . mark('stop', "$id:$created"); }
function stop_who(mixed $t): array
{
    $u = is_string($t) && preg_match('/^(\d{1,12})-[0-9a-f]{64}$/', $t, $m) ? q('SELECT u.id, u.created, r.lang FROM users u JOIN reminders r ON r.user = u.id WHERE u.id = ?', (int) $m[1])->fetch() : null;
    if (!$u || !hash_equals(stop_mark($u['id'], $u['created']), $t)) throw new Stop(404, 'unknown');
    return $u;
}
/** The next thing to do in the courses that have come furthest, at most two. */
function next_steps(int $user): array
{
    $p = progress($user); $had = array_column(certificates($user), 'course'); $out = [];
    foreach (rules()['courses'] as $c => $r) {
        $n = 0; $next = null;
        foreach ($r['steps'] as $s) { if (((int) strpos(A32, ($p[$c] ?? '')[intdiv($s[0], 5)] ?? '0')) >> $s[0] % 5 & 1) $n++; else $next ??= $s; }
        if ($n && !in_array($c, $had, true)) $out[] = ['n' => $n, 'of' => count($r['steps']), 'title' => $r['title'], 'next' => $next];
    }
    usort($out, fn($a, $b) => $b['n'] / $b['of'] <=> $a['n'] / $a['of']);
    return array_slice($out, 0, 2);
}
function remind_mail(array $u, int $done, int $goal): bool
{
    $sv = $u['rlang'] === 'sv'; $l = $sv ? 'sv' : 'en'; $w = 'https://edu.salmanyahya.com' . ($sv ? '/sv' : ''); $e = fn(string $s) => htmlspecialchars($s, ENT_QUOTES);
    $link = fn(string $to, string $t) => '<a href="' . $e($to) . '" style="color:#0b2530;font-weight:bold;">' . $e($t) . '</a>';
    $steps = next_steps($u['id']); $first = $w . '/'; $list = '';
    foreach ($steps as $i => $s) {
        $to = $s['next'] ? $s['next'][$sv ? 2 : 1] : "$w/account"; $t = $s['next'] ? $s['next'][$sv ? 4 : 3] : ($sv ? 'Ett stort projekt och slutprovet är kvar' : 'A big project and the final exam are left'); if (!$i) $first = $to;
        $list .= '<p style="margin:0 0 18px;padding:0 0 0 16px;border-left:4px solid #ff5b14;">' . $e($s['title'][$l]) . ($sv ? ", {$s['n']} av {$s['of']} steg klara" : ", {$s['n']} of {$s['of']} steps done") . '<br>' . ($sv ? 'Nästa: ' : 'Next: ') . $link($to, $t) . '</p>';
    }
    $title = $sv ? 'Dags för en lektion?' : 'Time for a lesson?'; $stop = stop_mark($u['id'], $u['created']);
    $week = $sv ? ($done ? "Du har studerat {$done} av {$goal} dagar den senaste veckan." : 'Den senaste veckan blev det inget studerat. Det händer. En kort lektion räcker för att komma igång igen.')
                : ($done ? "You have studied {$done} of {$goal} days in the last week." : 'You did not study in the last week. That happens. One short lesson is enough to get going again.');
    $text = '<p style="margin:0 0 22px;">' . $week . '</p>' . ($list ?: '<p style="margin:0 0 22px;">' . ($sv ? 'Välj en kurs och börja med den första lektionen.' : 'Choose a course and start with the first lesson.') . '</p>')
        . '<p style="margin:26px 0 22px;"><a href="' . $e($first) . '" style="display:inline-block;background:#0b2530;color:#ffffff;font-weight:bold;text-decoration:none;padding:14px 26px;border-radius:8px;">' . ($list ? ($sv ? 'Fortsätt' : 'Continue') : ($sv ? 'Välj en kurs' : 'Choose a course')) . '</a></p>'
        . '<p style="margin:0 0 30px;">' . ($sv ? 'Bara tre minuter över? Ta ' : 'Only three minutes? Take ') . $link("$w/today", $sv ? 'dagens fem frågor' : 'today’s five questions') . '.</p>'
        . '<p style="margin:0;padding-top:18px;border-top:1px solid #b9c5ca;font-size:14px;">' . ($sv ? 'Du får det här för att du har valt en påminnelse i veckan under Mitt konto. ' : 'You get this because you chose a weekly reminder under My account. ') . '<a href="' . "$w/reminder#$stop" . '" style="color:#0b2530;">' . ($sv ? 'Sluta skicka påminnelser' : 'Stop the reminders') . '</a></p>';
    $head = ["List-Unsubscribe: <https://edu.salmanyahya.com/api.php?stop=$stop>", 'List-Unsubscribe-Post: List-Unsubscribe=One-Click', 'Auto-Submitted: auto-generated'];
    require_once is_file(dirname(__DIR__) . '/public_html/api/mail.php') ? dirname(__DIR__) . '/public_html/api/mail.php' : dirname(__DIR__, 2) . '/site/api/mail.php';
    $html = emailLayout($l, $title, $text);
    if (folder() !== __DIR__) return !is_file(folder() . '/mail-fails') && file_put_contents(folder() . "/remind-{$u['id']}.json", json_encode(['to' => $u['email'], 'title' => $title, 'html' => $html, 'head' => $head, 'stop' => $stop])) !== false;   // a test: no real mail
    return sendEmailSMTP(smtpConfig(), $u['email'], $title, $html, null, false, $head);
}
/** Run by cron some hours in a row, so that a mail that failed gets another try:  php app.php remind */
function remind(): array
{
    $lock = fopen(folder() . '/remind.lock', 'c'); if (!$lock || !flock($lock, LOCK_EX | LOCK_NB)) return ['busy' => true];
    $today = intdiv(time(), DAY); $out = ['sent' => 0, 'goal' => 0, 'failed' => 0]; $row = 0;
    $day = (int) (new DateTime('now', new DateTimeZone('Europe/Stockholm')))->format('N');
    foreach (q('SELECT u.*, r.lang AS rlang, r.sent FROM reminders r JOIN users u ON u.id = r.user WHERE r.day = ? AND r.sent < ? AND u.seen > ? ORDER BY r.sent LIMIT 100', $day, time() - REMIND_GAP, time() - REMIND_REST * DAY)->fetchAll() as $u) {
        $goal = profile($u['id'])['goal'] ?? 3; $done = (int) q('SELECT count(*) FROM days WHERE user = ? AND day > ? AND day <= ?', $u['id'], $today - 7, $today)->fetchColumn();
        if ($done >= $goal) { $out['goal']++; continue; }
        if (!q('UPDATE reminders SET sent = ? WHERE user = ? AND sent = ? AND day = ?', time(), $u['id'], $u['sent'], $day)->rowCount()) continue;   // turned off a moment ago
        if (remind_mail($u, $done, $goal)) { $out['sent']++; $row = 0; if (folder() === __DIR__) usleep(700000); }
        else { q('UPDATE reminders SET sent = ? WHERE user = ?', $u['sent'], $u['id']); $out['failed']++; if (++$row === 3) break; }
    }
    return $out;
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
function right_code(string $h, string $token, string $code): array
{
    if (!q('UPDATE codes SET tries = tries + 1 WHERE token = ? AND tries < 5 AND expires > ?', $h, time())->rowCount()) throw new Stop(403, 'old');
    $row = q('SELECT * FROM codes WHERE token = ?', $h)->fetch();
    if (!hash_equals($row['code'], mark('code', "$token:$code"))) throw new Stop(403, $row['tries'] < 5 ? 'code' : 'old');
    return $row;
}
/** A new address for the account: the code that was sent there proves that it is theirs. */
function move(array $u, array $in): array
{
    $token = is_string($in['token'] ?? null) ? $in['token'] : ''; $code = is_string($in['code'] ?? null) ? preg_replace('/\D/', '', $in['code']) : ''; $h = mark('ask', $token);
    $row = right_code($h, $token, $code);
    if (!q('DELETE FROM codes WHERE token = ?', $h)->rowCount()) throw new Stop(403, 'old');
    if ($row['email'] !== $u['email'] && q('SELECT 1 FROM users WHERE email = ?', $row['email'])->fetchColumn()) throw new Stop(409, 'taken');
    q('UPDATE users SET email = ? WHERE id = ?', $row['email'], $u['id']);
    q('DELETE FROM sessions WHERE user = ? AND token <> ?', $u['id'], mark('session', (string) ($_COOKIE['edu_s'] ?? '')));   // other devices log in again
    return about(['email' => $row['email']] + $u);
}
/** The answer says that somebody is new only after the right code, so nobody can find out who has an account. */
function login(array $in, string $lang): array
{
    $token = is_string($in['token'] ?? null) ? $in['token'] : ''; $code = is_string($in['code'] ?? null) ? preg_replace('/\D/', '', $in['code']) : ''; $h = mark('ask', $token);
    $row = right_code($h, $token, $code);
    $u = q('SELECT * FROM users WHERE email = ?', $row['email'])->fetch();
    if (!$u && ($in['agree'] ?? false) !== true) return ['new' => true];
    if (!q('DELETE FROM codes WHERE token = ?', $h)->rowCount()) throw new Stop(403, 'old');   // a code works once
    if (!$u) { q('INSERT OR IGNORE INTO users(email, lang, created, seen) VALUES(?, ?, ?, ?)', $row['email'], $lang, time(), time()); $u = q('SELECT * FROM users WHERE email = ?', $row['email'])->fetch(); }
    $s = bin2hex(random_bytes(32)); q('INSERT INTO sessions VALUES(?, ?, ?)', mark('session', $s), $u['id'], time());
    q('UPDATE users SET seen = ?, lang = ? WHERE id = ?', time(), $lang, $u['id']);
    bake('edu_s', $s, SESSION_DAYS, true);
    return about($u);
}
function about(array $u): array { return ['email' => $u['email'], 'progress' => (object) progress($u['id']), 'certs' => certificates($u['id']), 'profile' => (object) profile($u['id']), 'photo' => photo_at($u['id']), 'remind' => remind_day($u['id']), 'days' => days($u['id']), 'exams' => (object) exams($u['id'])]; }

/** Removes everything about a person, also from the safety copies. */
function erase(PDO $db, int $id): void
{
    $db->exec('PRAGMA busy_timeout = 8000; PRAGMA foreign_keys = ON; PRAGMA secure_delete = ON');
    foreach (['DELETE FROM certs WHERE user = ?', 'DELETE FROM codes WHERE email = (SELECT email FROM users WHERE id = ?)', 'DELETE FROM users WHERE id = ?'] as $sql) $db->prepare($sql)->execute([$id]);   // the rest goes with the user
}

function run(string $do, array $in): array
{
    $lang = ($in['lang'] ?? '') === 'sv' ? 'sv' : 'en';
    switch ($do) {
        case 'ask': return ask($in, $lang);
        case 'login': return login($in, $lang);
        case 'me': return about(user());
        case 'sync': $u = user(); add($u['id'], $in['progress'] ?? []); add_days($u['id'], $in['days'] ?? []); if (!isset($_COOKIE['edu_in'])) bake('edu_in', '1', SESSION_DAYS, false); return ['progress' => (object) progress($u['id']), 'days' => days($u['id'])];
        case 'profile': return save_profile(user(), $in['profile'] ?? null);
        case 'photo': $u = user(); limit('photo:' . $u['id'], 30, 3600); return save_photo($u, $in['photo'] ?? null);
        case 'remind': return set_reminder(user(), $in['day'] ?? null, $lang);
        case 'exam': return exam(user(), $in, $lang);
        case 'answers': return hand_in(user(), $in);
        case 'move': return move(user(), $in);
        case 'cert': return certificate(user(), $in);
        case 'data': $u = user(); return ['email' => $u['email'], 'language' => $u['lang'], 'created' => date('c', $u['created']), 'last_seen' => date('c', $u['seen']), 'logins' => (int) q('SELECT count(*) FROM sessions WHERE user = ?', $u['id'])->fetchColumn(), 'progress' => (object) progress($u['id']), 'certificates' => array_map(fn($c) => ['issued' => date('c', $c['issued'])] + $c, certificates($u['id'])),
            'profile' => (object) profile($u['id']), 'picture_jpeg_base64' => base64_encode((string) q('SELECT jpg FROM photos WHERE user = ?', $u['id'])->fetchColumn()), 'reminder_weekday' => remind_day($u['id']) ?: null, 'study_days' => array_map(fn($d) => gmdate('Y-m-d', $d * DAY), days($u['id'])),
            'exams' => array_map(fn($e) => ['course' => $e['course'], 'started' => date('c', $e['started']), 'finished' => $e['done'] ? date('c', $e['done']) : null, 'score' => $e['score'], 'passed' => (bool) $e['passed']], q('SELECT * FROM exams WHERE user = ? ORDER BY id', $u['id'])->fetchAll())];
        case 'logout': q('DELETE FROM sessions WHERE token = ?', mark('session', (string) ($_COOKIE['edu_s'] ?? ''))); leave(); return ['ok' => true];
        case 'delete': $u = user(); if (($in['sure'] ?? false) !== true) throw new Stop(400, 'data');
            erase(db(), $u['id']); foreach (glob(folder() . '/copy-*.db') as $f) erase(new PDO("sqlite:$f", null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]), $u['id']);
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
        elseif ($_SERVER['REQUEST_METHOD'] === 'GET' && isset($_GET['photo'])) {   // only your own
            $jpg = q('SELECT jpg FROM photos WHERE user = ?', user()['id'])->fetchColumn(); if (!$jpg) throw new Stop(404, 'photo');
            header('Content-Type: image/jpeg'); header("Content-Security-Policy: default-src 'none'"); echo $jpg; return;
        } elseif (isset($_GET['stop'])) {   // POST comes from the stop button, here or in the mail program. GET changes nothing, because mail filters open links
            $u = stop_who($_GET['stop']);
            if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Content-Type: text/plain'); header('Location: ' . ($u['lang'] === 'sv' ? '/sv' : '') . '/reminder#' . $_GET['stop'], true, 303); return; }
            q('UPDATE reminders SET day = 0 WHERE user = ?', $u['id']); $out = ['ok' => true];
        } else {
            if ($_SERVER['REQUEST_METHOD'] !== 'POST') throw new Stop(405, 'data');
            // only our own pages may ask: other sites cannot send this type or this origin
            if (preg_replace('#^https?://#', '', $_SERVER['HTTP_ORIGIN'] ?? '') !== $_SERVER['HTTP_HOST'] || !str_starts_with($_SERVER['CONTENT_TYPE'] ?? '', 'application/json')) throw new Stop(403, 'origin');
            $in = json_decode(file_get_contents('php://input', false, null, 0, 700000), true, 6);
            if (is_array($in) && ($in['do'] ?? '') !== 'photo' && (int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 20000) throw new Stop(413, 'data');
            if (!is_array($in) || !is_string($in['do'] ?? null)) throw new Stop(400, 'data');
            $out = run($in['do'], $in);
        }
        echo json_encode($out, JSON_UNESCAPED_UNICODE);
        if (function_exists('fastcgi_finish_request')) fastcgi_finish_request();
        try { daily(); } catch (Throwable $e) { error_log('edu-account daily: ' . $e->getMessage()); }
    } catch (Stop $e) { http_response_code($e->status); echo json_encode(['error' => $e->error] + $e->more); }
    catch (Throwable $e) { error_log('edu-account: ' . $e->getMessage()); http_response_code(500); echo json_encode(['error' => 'server']); }
}

if (PHP_SAPI !== 'cli') {
    ini_set('log_errors', '1');
    if (!dev()) { ini_set('error_log', __DIR__ . '/errors.log'); }
    serve();
} elseif (($argv[1] ?? '') === 'remind' && realpath($argv[0]) === __FILE__) {
    ini_set('log_errors', '1'); ini_set('error_log', folder() . '/errors.log');
    try { $r = remind(); echo json_encode($r), "\n"; if (!empty($r['failed'])) error_log("edu-account remind: {$r['failed']} not sent"); } catch (Throwable $e) { error_log('edu-account remind: ' . $e->getMessage()); exit(1); }
}
