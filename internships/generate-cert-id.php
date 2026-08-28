<?php
session_start();
require_once '../db_connect.php';

header('Content-Type: application/json');

if (!isset($_SESSION['user_id'])) {
    echo json_encode(['status' => 'error', 'message' => 'Not logged in']);
    exit();
}

$data = json_decode(file_get_contents('php://input'), true);
if (!$data || !isset($data['course_name']) || !isset($data['start_date']) || !isset($data['end_date'])) {
    echo json_encode(['status' => 'error', 'message' => 'Invalid request data']);
    exit();
}

$userId = $_SESSION['user_id'];
$courseName = $data['course_name'];
$startDate = date('Y-m-d', strtotime($data['start_date']));
$endDate = date('Y-m-d', strtotime($data['end_date']));

try {
    // Check if certificate already exists for this user and course
    $stmt = $conn->prepare("SELECT certificate_id FROM certificates WHERE user_id = ? AND course_name = ?");
    $stmt->execute([$userId, $courseName]);
    $existing = $stmt->fetch(PDO::FETCH_ASSOC);

    if ($existing) {
        echo json_encode([
            'status' => 'success', 
            'certificate_id' => $existing['certificate_id']
        ]);
        exit();
    }

    // Generate new unique ID (e.g., OFC-2026-A1B2C3D4)
    $uniqueHash = strtoupper(substr(md5(uniqid(rand(), true)), 0, 8));
    $certId = "OFC-" . date('Y') . "-" . $uniqueHash;

    // Insert into database
    $stmt = $conn->prepare("INSERT INTO certificates (certificate_id, user_id, course_name, start_date, end_date) VALUES (?, ?, ?, ?, ?)");
    $stmt->execute([$certId, $userId, $courseName, $startDate, $endDate]);

    echo json_encode([
        'status' => 'success', 
        'certificate_id' => $certId
    ]);

} catch (PDOException $e) {
    echo json_encode(['status' => 'error', 'message' => 'Database error: ' . $e->getMessage()]);
}
?>
