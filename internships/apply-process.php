<?php
session_start();
require_once '../db_connect.php';

// 1. Check if table exists, create if not
$createTable = "CREATE TABLE IF NOT EXISTS applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    full_name VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(20),
    academic_year VARCHAR(50),
    internship_id VARCHAR(100),
    internship_name VARCHAR(255),
    resume_path VARCHAR(255),
    status VARCHAR(50) DEFAULT 'Processing',
    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)";
$conn->exec($createTable);

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $userId = $_SESSION['user_id'] ?? 0;
    $name = $_POST['name'] ?? '';
    $email = $_POST['email'] ?? '';
    $phone = $_POST['phone'] ?? '';
    $year = $_POST['year'] ?? '';
    $courseId = $_POST['course_id'] ?? '';
    $courseName = $_POST['course_name'] ?? '';

    // Handle File Upload
    $resumePath = '';
    if (isset($_FILES['resume']) && $_FILES['resume']['error'] == 0) {
        $uploadDir = 'uploads/resumes/';
        if (!is_dir($uploadDir)) mkdir($uploadDir, 0777, true);
        
        $fileName = time() . '_' . basename($_FILES['resume']['name']);
        $targetFile = $uploadDir . $fileName;
        
        if (move_uploaded_file($_FILES['resume']['tmp_name'], $targetFile)) {
            $resumePath = $targetFile;
        }
    }

    try {
        $stmt = $conn->prepare("INSERT INTO applications (user_id, full_name, email, phone, academic_year, internship_id, internship_name, resume_path) VALUES (?, ?, ?, ?, ?, ?, ?, ?)");
        $stmt->execute([$userId, $name, $email, $phone, $year, $courseId, $courseName, $resumePath]);

        echo json_encode(['status' => 'success', 'message' => 'Application submitted successfully!']);
    } catch (PDOException $e) {
        echo json_encode(['status' => 'error', 'message' => 'Database error: ' . $e->getMessage()]);
    }
    exit();
}
?>
