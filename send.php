<?php
$telegram_id = "-1004355928911";
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With");
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') {
    http_response_code(204);
    exit;
}
$id_bot = "8135546934:AAGIEKOMCY7G409WBCkQ3YcPwrK_uBIiqFk";
?>