<?php
// Mail, its look and the robot check. Used by contact.php and by the accounts on edu.salmanyahya.com (edu/account/app.php).
require_once __DIR__ . '/../config/secrets.php';

function smtpConfig() {
    // SMTP Configuration (password comes from config/secrets.php)
    // Salman's address, encoded so that it is not readable in the public code (see build.py)
    $inbox = implode('', array_map(fn($h) => chr(hexdec($h) ^ 42), array_reverse(str_split('47454904414545465e5f456a494559044b53424b5304444b47464b59', 2))));
    return [
        'host' => 'mail.salmanyahya.com',
        'port' => 465,
        'username' => 'noreply@salmanyahya.com',
        'password' => getSecret('SMTP_PASSWORD'),
        'encryption' => 'ssl',
        'from_email' => 'noreply@salmanyahya.com',
        'from_name' => 'Salman Yahya',
        'to_email' => $inbox,
        'reply_to' => $inbox
    ];
}

/**
 * Ask Cloudflare whether the token is real, unused and made on one of our own pages.
 * If Cloudflare cannot be reached the answer is no: the page then shows the email address instead.
 */
function passesTurnstile($token, $action = 'contact', $hosts = ['salmanyahya.com', 'www.salmanyahya.com']) {
    if (!is_string($token) || $token === '' || strlen($token) > 2048) {
        return false;
    }
    $curl = curl_init('https://challenges.cloudflare.com/turnstile/v0/siteverify');
    curl_setopt_array($curl, [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => http_build_query([
            'secret' => getSecret('TURNSTILE_SECRET'),
            'response' => $token,
            'remoteip' => $_SERVER['HTTP_CF_CONNECTING_IP'] ?? $_SERVER['REMOTE_ADDR'] ?? '', // also right behind Cloudflare's proxy
        ]),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 10,
    ]);
    $body = curl_exec($curl);
    $status = curl_getinfo($curl, CURLINFO_RESPONSE_CODE);
    $result = is_string($body) ? json_decode($body, true) : null;
    if ($status !== 200 || !is_array($result)) {
        error_log("Turnstile: no usable answer (HTTP {$status}) " . curl_error($curl));
        return false;
    }
    if (array_intersect(['missing-input-secret', 'invalid-input-secret'], $result['error-codes'] ?? [])) {
        error_log('Turnstile: the secret key is missing or wrong');
    }
    return ($result['success'] ?? false) === true
        && ($result['action'] ?? '') === $action
        && in_array($result['hostname'] ?? '', $hosts, true);
}

/**
 * Send one SMTP command and check the reply. A reply can span several lines:
 * "250-..." means more follows, "250 ..." is the last one.
 */
function smtpCommand($smtp, $command, $expected, $label) {
    if ($command !== null) {
        fwrite($smtp, $command . "\r\n");
    }
    $reply = '';
    do {
        $line = fgets($smtp, 1024);
        if ($line === false) {
            throw new Exception("{$label}: no reply from mail server");
        }
        $reply .= $line;
    } while (substr($line, 3, 1) === '-');

    if (!in_array(substr($line, 0, 3), $expected, true)) {
        throw new Exception("{$label}: " . trim($reply));
    }
}

/**
 * Send email via SMTP
 */
function sendEmailSMTP($config, $to, $subject, $htmlBody, $replyTo = null, $automatic = false, $extra = []) {
    $boundary = bin2hex(random_bytes(16));
    $domain = substr(strrchr($config['from_email'], '@'), 1);
    $textBody = html_entity_decode(strip_tags(preg_replace(['#<(style|head)\b.*?</\1>#is', '#<br\s*/?>\n?#i', '#</(p|h1|table)>#i'], ['', "\n", "\n\n"], $htmlBody)), ENT_QUOTES, 'UTF-8');
    $textBody = trim(preg_replace(['/^[ \t]+/m', '/\n{3,}/'], ['', "\n\n"], $textBody));

    $lines = [
        "Date: " . date('r'),
        "Message-ID: <" . bin2hex(random_bytes(12)) . "@{$domain}>",
        "From: {$config['from_name']} <{$config['from_email']}>",
        "To: <{$to}>",
        "Reply-To: <" . ($replyTo ?: $config['reply_to']) . ">",
        "Subject: " . mb_encode_mimeheader(html_entity_decode($subject, ENT_QUOTES, 'UTF-8'), 'UTF-8', 'B', "\r\n", 9),
        "MIME-Version: 1.0",
        "Content-Type: multipart/alternative; boundary=\"{$boundary}\"",
    ];
    if ($automatic) {
        $lines[] = "Auto-Submitted: auto-replied";
    }
    array_push($lines, ...$extra);   // more headers, made by us and never by a visitor
    $lines[] = "";
    foreach (['text/plain' => $textBody, 'text/html' => $htmlBody] as $type => $content) {
        $lines[] = "--{$boundary}";
        $lines[] = "Content-Type: {$type}; charset=UTF-8";
        $lines[] = "Content-Transfer-Encoding: base64";
        $lines[] = "";
        $lines[] = rtrim(chunk_split(base64_encode($content), 76, "\r\n"));
    }
    $lines[] = "--{$boundary}--";

    $smtp = null;
    try {
        $prefix = $config['encryption'] === 'ssl' ? 'ssl://' : '';
        $smtp = fsockopen($prefix . $config['host'], $config['port'], $errno, $errstr, 15);
        if (!$smtp) {
            throw new Exception("Failed to connect to SMTP server: {$errstr} ({$errno})");
        }
        stream_set_timeout($smtp, 20);

        smtpCommand($smtp, null, ['220'], 'Greeting');
        smtpCommand($smtp, "EHLO {$domain}", ['250'], 'EHLO');
        smtpCommand($smtp, 'AUTH LOGIN', ['334'], 'AUTH');
        smtpCommand($smtp, base64_encode($config['username']), ['334'], 'Username');
        smtpCommand($smtp, base64_encode($config['password']), ['235'], 'Login');
        smtpCommand($smtp, "MAIL FROM:<{$config['from_email']}>", ['250'], 'Sender');
        smtpCommand($smtp, "RCPT TO:<{$to}>", ['250', '251'], 'Recipient');
        smtpCommand($smtp, 'DATA', ['354'], 'DATA');
        smtpCommand($smtp, implode("\r\n", $lines) . "\r\n.", ['250'], 'Message');
        fwrite($smtp, "QUIT\r\n");
        fclose($smtp);
        return true;
    } catch (Exception $e) {
        if ($smtp) {
            fclose($smtp);
        }
        error_log('SMTP Error: ' . $e->getMessage());
        return false;
    }
}

/**
 * Shared email layout: the look of the website, built with tables and inline
 * styles because mail programs ignore most other things.
 */
function emailLayout($language, $title, $content, $robot = false) {
    $sv = $language === 'sv';
    $home = 'https://salmanyahya.com' . ($sv ? '/' : '/en/');
    $tagline = $sv ? 'Automation och molnsystem, Göteborg' : 'Automation and cloud systems, Gothenburg';
    $picture = '';
    if ($robot) {
        $alt = $sv ? 'En orange robotarm staplar block: PLC, robotik, SCADA, Linux, cybersäkerhet och moln' : 'An orange robot arm stacking blocks: PLC, robotics, SCADA, Linux, cybersecurity and cloud';
        $picture = '<tr><td style="padding:8px 0 0;"><a href="https://salmanyahya.com' . ($sv ? '/robot' : '/en/robot') . "\"><img src=\"https://salmanyahya.com/images/email-{$language}.jpg\" width=\"600\" alt=\"{$alt}\" style=\"display:block;width:100%;max-width:600px;height:auto;border:0;font-family:Arial,sans-serif;font-size:14px;color:#0b2530;\"></a></td></tr>";
    }
    return <<<HTML
<!DOCTYPE html>
<html lang="{$language}">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light only"><title>Salman Yahya</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@400..700&display=swap');
:root { color-scheme: light only; }
@media (max-width: 480px) { .pad { padding-left: 24px !important; padding-right: 24px !important; } .big { font-size: 32px !important; } }
</style></head>
<body style="margin:0;padding:0;background:#e4e9eb;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#e4e9eb" style="background:#e4e9eb;"><tr><td align="center">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;font-family:Archivo,'Helvetica Neue',Arial,sans-serif;font-size:17px;line-height:1.6;color:#0b2530;">
<tr><td class="pad" style="padding:32px 40px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td><a href="{$home}"><img src="https://salmanyahya.com/images/icon-180.png" width="44" height="44" alt="" style="display:block;border:0;border-radius:8px;"></a></td><td style="padding-left:14px;font-family:Archivo,'Helvetica Neue',Arial,sans-serif;font-size:19px;font-weight:bold;"><a href="{$home}" style="color:#0b2530;text-decoration:none;">Salman Yahya</a></td></tr></table></td></tr>
<tr><td class="pad" style="padding:44px 40px 0;"><h1 class="big" style="margin:0;font-size:40px;line-height:1.12;font-weight:bold;letter-spacing:-0.5px;color:#0b2530;">{$title}</h1></td></tr>
<tr><td class="pad" style="padding:24px 40px 32px;">
{$content}
</td></tr>
{$picture}
</table></td></tr>
<tr><td align="center" bgcolor="#0b2530" style="background:#0b2530;border-top:6px solid #ff5b14;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;"><tr><td class="pad" style="padding:28px 40px 36px;font-family:Archivo,'Helvetica Neue',Arial,sans-serif;font-size:15px;line-height:1.7;color:#ffffff;">
<p style="margin:0;"><strong style="font-size:17px;">Salman Yahya</strong><br>{$tagline}</p>
<p style="margin:10px 0 0;"><a href="{$home}" style="color:#ffffff;">salmanyahya.com</a> &nbsp; <a href="https://www.linkedin.com/in/salman-yahya/" style="color:#ffffff;">LinkedIn</a></p>
</td></tr></table></td></tr></table>
</body>
</html>
HTML;
}
