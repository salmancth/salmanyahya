<?php // Local preview only. Never upload. The form is simulated, so no mail is sent.
$u = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH); $r = __DIR__ . '/site';
if ($u === '/api/contact.php') { header('Content-Type: application/json'); usleep(600000); echo '{"success":true}'; return; }
if ($u === '/') $u = '/index.html'; elseif ($u === '/en/' || $u === '/en') $u = '/en/index.html';
elseif (is_file("$r$u.html")) $u .= '.html';
$f = realpath("$r$u");
if (!$f || !is_file($f) || strpos($f, realpath($r)) !== 0 || str_ends_with($f, '.php')) { http_response_code(404); echo 'Not found'; return; }
$m = ['html'=>'text/html; charset=utf-8','css'=>'text/css','js'=>'text/javascript','svg'=>'image/svg+xml','webp'=>'image/webp','png'=>'image/png','xml'=>'text/xml'];
header('Content-Type: ' . ($m[pathinfo($f, PATHINFO_EXTENSION)] ?? 'text/plain')); header('Cache-Control: no-store'); readfile($f);
