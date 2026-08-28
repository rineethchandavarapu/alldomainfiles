<?php
session_start();
require_once '../db_connect.php';

header('Content-Type: application/json');

// Check if user is logged in
if (!isset($_SESSION['user_id'])) {
    echo json_encode(['status' => 'error', 'message' => 'User not logged in']);
    exit();
}

// Get the POST data
$data = json_decode(file_get_contents('php://input'), true);

if (isset($data['course_id'], $data['payment_id'], $data['amount'])) {
    $userId = $_SESSION['user_id'];
    $courseId = $data['course_id'];
    $courseName = $data['course_name'] ?? 'Unknown Course';
    $paymentId = $data['payment_id'];
    $amount = (float)$data['amount'];

    try {
        // Insert into enrollments table
        $stmt = $conn->prepare("INSERT INTO enrollments (user_id, course_id, course_name, payment_id, amount) VALUES (?, ?, ?, ?, ?)");
        $stmt->execute([$userId, $courseId, $courseName, $paymentId, $amount]);

        echo json_encode(['status' => 'success', 'message' => 'Enrollment saved successfully']);
    } catch (PDOException $e) {
        echo json_encode(['status' => 'error', 'message' => 'Database error: ' . $e->getMessage()]);
    }
} else {
    echo json_encode(['status' => 'error', 'message' => 'Invalid data provided']);
}
?>
