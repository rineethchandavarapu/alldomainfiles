<?php
header('Content-Type: application/json');
require_once '../db_connect.php';

try {
    $stmt = $conn->query("SELECT * FROM internship_videos ORDER BY created_at DESC");
    $videos = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($videos);
} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode(['error' => "Failed to fetch videos"]);
}
?>
