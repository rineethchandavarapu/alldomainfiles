<?php
session_start();
require_once '../db_connect.php';

if ($_SERVER['REQUEST_METHOD'] == 'POST' && isset($_POST['name'], $_POST['email'], $_POST['password'], $_POST['confirm_password'])) {
    $fullName = trim($_POST['name']);
    $email = trim($_POST['email']);
    $password = $_POST['password'];
    $confirmPassword = $_POST['confirm_password'];

    if ($password !== $confirmPassword) {
        header("Location: signup.html?error=Passwords do not match");
        exit();
    }

    $hashedPassword = password_hash($password, PASSWORD_DEFAULT);

    try {
        $stmt = $conn->prepare("INSERT INTO users (full_name, email, password) VALUES (?, ?, ?)");
        $stmt->execute([$fullName, $email, $hashedPassword]);

        $_SESSION['user_id'] = $conn->lastInsertId();
        $_SESSION['user_name'] = $fullName;
        
        // Use a small JS bridge to sync session to localStorage
        echo "<script>
            localStorage.setItem('isLoggedIn', 'true');
            localStorage.setItem('user_name', '" . addslashes($fullName) . "');
            localStorage.setItem('user_email', '" . addslashes($email) . "');
            window.location.href = 'dashboard.html';
        </script>";
        exit();
    } catch (PDOException $e) {
        // Redirect back with error if email exists
        header("Location: signup.html?error=Email already registered");
        exit();
    }
} else {
    header("Location: signup.html");
    exit();
}
?>
