<?php
// config/secrets.php
// Looks up secrets. Contains no secret values, so it is safe to commit.
//
// Order: 1) environment variable
//        2) salmanyahya-secrets.php, one level ABOVE public_html on the server
//           (template: config/secrets.example.php)

function getSecret($name)
{
    $value = getenv($name);
    if ($value !== false && $value !== '') {
        return $value;
    }

    static $secrets = null;
    if ($secrets === null) {
        $file = dirname(__DIR__, 2) . '/salmanyahya-secrets.php';
        $loaded = is_file($file) ? require $file : [];
        $secrets = is_array($loaded) ? $loaded : [];
    }

    if (empty($secrets[$name])) {
        error_log("Missing secret: {$name}");
        return '';
    }

    return $secrets[$name];
}
