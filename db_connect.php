<?php
$host = "localhost";
$dbname = "u642834219_ourfirstcode";
$username = "u642834219_ofc_user";
$password = "Klenny@1234";

try {
    $conn = new PDO("mysql:host=$host;dbname=$dbname", $username, $password);
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    // Ensure users table exists
    $usersTable = "CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        full_name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )";
    $conn->exec($usersTable);

    // Ensure certificates table exists
    $certificatesTable = "CREATE TABLE IF NOT EXISTS certificates (
        id INT AUTO_INCREMENT PRIMARY KEY,
        certificate_id VARCHAR(50) NOT NULL UNIQUE,
        user_id INT NOT NULL,
        course_name VARCHAR(255) NOT NULL,
        start_date DATE NOT NULL,
        end_date DATE NOT NULL,
        issued_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )";
    $conn->exec($certificatesTable);

} catch(PDOException $e) {
    die("Database connection failed: " . $e->getMessage());
}
?>
