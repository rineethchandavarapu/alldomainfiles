<?php
session_start();
require_once '../db_connect.php';

if ($_SERVER['REQUEST_METHOD'] == 'POST' && isset($_POST['email'], $_POST['password'])) {
    $email = trim($_POST['email']);
    $password = $_POST['password'];

    // --- SUPERUSER BYPASS ---
    if ($email === 'admin' && $password === '1234') {
        $_SESSION['user_id'] = 0; // Dummy admin ID
        $_SESSION['user_name'] = 'Administrator';

        echo "<script>
            localStorage.setItem('isLoggedIn', 'true');
            localStorage.setItem('user_name', 'Administrator');
            localStorage.setItem('user_email', 'admin');
            
            // Pre-set some purchased courses for the admin UI simulation
            localStorage.setItem('purchasedCourses', JSON.stringify(['course_1', 'course_2', 'course_3']));
            
            window.location.href = 'dashboard.html';
        </script>";
        exit();
    }
    // ------------------------

    try {
        $stmt = $conn->prepare("SELECT id, full_name, password FROM users WHERE email = ?");
        $stmt->execute([$email]);
        $user = $stmt->fetch(PDO::FETCH_ASSOC);

        if ($user && password_verify($password, $user['password'])) {
            $_SESSION['user_id'] = $user['id'];
            $_SESSION['user_name'] = $user['full_name'];

            // Bridge to sync with the site's existing JS localStorage
            echo "<script>
                localStorage.setItem('isLoggedIn', 'true');
                localStorage.setItem('user_name', '" . addslashes($user['full_name']) . "');
                localStorage.setItem('user_email', '" . addslashes($email) . "');
                window.location.href = 'dashboard.html';
            </script>";
            exit();
        } else {
            header("Location: signin.html?error=Invalid email or password");
            exit();
        }
    } catch (PDOException $e) {
        die("Login failed. Contact support.");
    }
}
?>
