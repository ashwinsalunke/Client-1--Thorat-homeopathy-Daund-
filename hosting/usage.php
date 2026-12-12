<?php
// Optional production-only relay. Credentials live in the hosting environment.
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
$origin = '{{origin}}';
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || ($_SERVER['HTTP_ORIGIN'] ?? '') !== $origin) {
    http_response_code(403);
    exit;
}
$action = file_get_contents('php://input', false, null, 0, 32);
if (!in_array($action, ['appointment_request', 'whatsapp_click', 'telephone_click', 'directions_click'], true)) {
    http_response_code(400);
    exit;
}
$id = getenv('CLINIC_GA4_ID');
$secret = getenv('CLINIC_GA4_SECRET');
if (!preg_match('/^G-[A-Z0-9]+$/D', (string) $id) || !$secret || !function_exists('curl_init')) {
    http_response_code(503);
    exit;
}
// A separate random ID per action prevents patient journeys from being assembled.
$payload = [
    'client_id' => bin2hex(random_bytes(16)),
    'consent' => ['ad_user_data' => 'DENIED', 'ad_personalization' => 'DENIED'],
    'events' => [['name' => $action]],
];
$query = http_build_query(['measurement_id' => $id, 'api_secret' => $secret]);
$client = curl_init('https://www.google-analytics.com/mp/collect?' . $query);
curl_setopt_array($client, [
    CURLOPT_POST => true, CURLOPT_POSTFIELDS => json_encode($payload),
    CURLOPT_HTTPHEADER => ['Content-Type: application/json'],
    CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 3,
]);
curl_exec($client);
$status = curl_getinfo($client, CURLINFO_RESPONSE_CODE);
http_response_code($status >= 200 && $status < 300 ? 204 : 502);
