<?php
require_once '../db_connect.php';

$name = "Admin Tester";
$email = "admin";
$password = "1234";
$hashed = password_hash($password, PASSWORD_DEFAULT);

try {
    // Check if exists
    $check = $conn->prepare("SELECT id FROM users WHERE email = ?");
    $check->execute([$email]);
    if ($check->fetch()) {
        echo "Admin user 'admin' already exists!";
    } else {
        $stmt = $conn->prepare("INSERT INTO users (full_name, email, password) VALUES (?, ?, ?)");
        $stmt->execute([$name, $email, $hashed]);
        echo "Superuser created successfully!<br>";
        echo "Email: admin<br>";
        echo "Password: 1234";
    }
} catch (PDOException $e) {
    echo "Error: " . $e->getMessage();
}
?>
