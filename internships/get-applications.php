<?php
session_start();
require_once '../db_connect.php';

header('Content-Type: application/json');

if (!isset($_SESSION['user_id'])) {
    echo json_encode([]);
    exit();
}

$stmt = $conn->prepare("SELECT internship_name as name, DATE(applied_at) as date, status FROM applications WHERE user_id = ? ORDER BY applied_at DESC");
$stmt->execute([$_SESSION['user_id']]);
$apps = $stmt->fetchAll(PDO::FETCH_ASSOC);

echo json_encode($apps);
?>
