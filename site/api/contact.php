<?php
/**
 * Contact Form Email Handler with SMTP
 * Handles contact form submissions and sends emails via SMTP
 */

// Enable error reporting for debugging (disable in production)
error_reporting(E_ALL);
ini_set('display_errors', 0); // Set to 0 in production
ini_set('log_errors', 1);
ini_set('error_log', dirname(__DIR__, 2) . '/logs/contact-form.log'); // outside public_html

// CORS headers
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
header('Content-Type: application/json; charset=utf-8');

// Handle preflight requests
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

// Only accept POST requests
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method not allowed']);
    exit();
}

// Get POST data
$input = file_get_contents('php://input');
$data = json_decode($input, true);

// Validate input
if (!$data || !isset($data['name']) || !isset($data['email']) || !isset($data['message'])) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Missing required fields']);
    exit();
}

$name = trim($data['name']);
$email = trim($data['email']);
$subject = isset($data['subject']) ? trim($data['subject']) : 'Nytt meddelande från kontaktformulär';
$message = trim($data['message']);
$language = (isset($data['language']) && $data['language'] === 'en') ? 'en' : 'sv';
$name = mb_substr($name, 0, 100);
$subject = mb_substr($subject, 0, 150);
$message = mb_substr($message, 0, 10000);

// Validate email
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Invalid email address']);
    exit();
}

// Only people: the browser sends a Cloudflare Turnstile token, checked here before any mail is sent
require_once __DIR__ . '/mail.php';
if (!passesTurnstile($data['cf-turnstile-response'] ?? null)) {
    http_response_code(403);
    echo json_encode(['success' => false, 'message' => $language === 'sv' ? 'Robotkontrollen misslyckades. Försök igen.' : 'The robot check failed. Please try again.']);
    exit();
}

// Sanitize inputs
$name = htmlspecialchars($name, ENT_QUOTES, 'UTF-8');
$subject = htmlspecialchars($subject, ENT_QUOTES, 'UTF-8');
$message = htmlspecialchars($message, ENT_QUOTES, 'UTF-8');

$smtp_config = smtpConfig();

try {
    // Send notification to admin
    $adminEmailSent = sendEmailSMTP(
        $smtp_config,
        $smtp_config['to_email'],
        "Kontaktformuläret: {$subject}",
        getAdminEmailTemplate($name, $email, $subject, $message),
        $email // Reply-To sender's email
    );

    // Send auto-reply to sender
    $autoReplySent = sendEmailSMTP(
        $smtp_config,
        $email,
        getAutoReplySubject($language),
        getAutoReplyTemplate($name, $language),
        $smtp_config['reply_to'], // Reply-To Salman's email
        true
    );

    if ($adminEmailSent) {
        http_response_code(200);
        echo json_encode([
            'success' => true,
            'message' => $language === 'sv' 
                ? 'Tack för ditt meddelande! Jag återkommer inom kort.' 
                : 'Thank you for your message! I will get back to you soon.'
        ]);
    } else {
        throw new Exception('Failed to send email');
    }

} catch (Exception $e) {
    error_log('Email error: ' . $e->getMessage());
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'message' => $language === 'sv' 
            ? 'Ett fel uppstod vid skickandet. Försök igen senare.' 
            : 'An error occurred while sending. Please try again later.'
    ]);
}

/**
 * Notification to Salman
 */
function getAdminEmailTemplate($name, $email, $subject, $message) {
    $date = (new DateTime('now', new DateTimeZone('Europe/Stockholm')))->format('Y-m-d H:i');
    $text = nl2br($message);
    return emailLayout('sv', 'Nytt meddelande', <<<HTML
<p style="margin:0 0 18px;">{$name} har skrivit till dig via kontaktformuläret.</p>
<p style="margin:0 0 22px;"><strong>Ämne:</strong> {$subject}<br>
<strong>E-post:</strong> {$email}<br>
<strong>Datum:</strong> {$date}</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#f6f8f9" style="background:#f6f8f9;border-top:4px solid #ff5b14;padding:22px 24px;word-break:break-word;">{$text}</td></tr></table>
<p style="margin:22px 0 0;">Svara på det här mejlet så går svaret direkt till {$name}.</p>
HTML);
}

/**
 * Auto-reply subject based on language
 */
function getAutoReplySubject($language) {
    return $language === 'sv' ? 'Jag har fått ditt meddelande' : 'I have received your message';
}

/**
 * Auto-reply. The name is left out if it looks like a link, so that the form
 * cannot be used to send advertising to other people.
 */
function getAutoReplyTemplate($name, $language) {
    $plain = mb_strlen($name) <= 60 && !preg_match('#[/@]|www|\.\w{2,}#i', $name);
    if ($language === 'sv') {
        $hello = $plain ? "Hej {$name}," : 'Hej,';
        return emailLayout('sv', 'Tack, jag har fått ditt meddelande', <<<HTML
<p style="margin:0 0 18px;">{$hello}</p>
<p style="margin:0 0 18px;">Tack för att du hörde av dig. Jag svarar oftast inom 24 timmar på vardagar.</p>
<p style="margin:0 0 18px;">Vill du lägga till något? Svara på det här mejlet så når det mig direkt.</p>
<p style="margin:0;">Vänliga hälsningar,<br><strong>Salman</strong></p>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin-top:28px;"><tr><td bgcolor="#0b2530" style="background:#0b2530;border-radius:6px;"><a href="https://salmanyahya.com/robot" style="display:inline-block;padding:15px 28px;font-weight:bold;color:#ffffff;text-decoration:none;">Kör roboten medan du väntar</a></td></tr></table>
HTML, true);
    }
    $hello = $plain ? "Hello {$name}," : 'Hello,';
    return emailLayout('en', 'Thank you, I have your message', <<<HTML
<p style="margin:0 0 18px;">{$hello}</p>
<p style="margin:0 0 18px;">Thank you for getting in touch. I usually reply within 24 hours on weekdays.</p>
<p style="margin:0 0 18px;">Want to add something? Reply to this email and it will reach me directly.</p>
<p style="margin:0;">Best regards,<br><strong>Salman</strong></p>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin-top:28px;"><tr><td bgcolor="#0b2530" style="background:#0b2530;border-radius:6px;"><a href="https://salmanyahya.com/en/robot" style="display:inline-block;padding:15px 28px;font-weight:bold;color:#ffffff;text-decoration:none;">Drive the robot while you wait</a></td></tr></table>
HTML, true);
}
