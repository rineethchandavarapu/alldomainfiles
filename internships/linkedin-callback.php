<?php
session_start();
require_once '../db_connect.php';

// LinkedIn Credentials
$clientID = '86zf0apyenrh3e';
$clientSecret = 'WPL_AP1.3GoIY4cLj1UAVljO.ioqA8g==';
$redirectUri = '/internships/linkedin-callback.php';

if (isset($_GET['code'])) {
    $code = $_GET['code'];

    // 1. Exchange Code for Access Token
    $tokenUrl = "https://www.linkedin.com/oauth/v2/accessToken";
    $params = [
        'grant_type' => 'authorization_code',
        'code' => $code,
        'client_id' => $clientID,
        'client_secret' => $clientSecret,
        'redirect_uri' => $redirectUri,
    ];

    $ch = curl_init($tokenUrl);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false); // For compatibility
    curl_setopt($ch, CURLOPT_HTTPHEADER, ["Content-Type: application/x-www-form-urlencoded"]);
    curl_setopt($ch, CURLOPT_POSTFIELDS, http_build_query($params));
    $response = curl_exec($ch);
    $curl_error = curl_error($ch);
    curl_close($ch);

    $tokenData = json_decode($response, true);

    if (isset($tokenData['access_token'])) {
        $accessToken = $tokenData['access_token'];

        // 2. Get User Info from LinkedIn (OpenID Connect)
        $userInfoUrl = "https://api.linkedin.com/v2/userinfo";
        $ch = curl_init($userInfoUrl);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
        curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
        curl_setopt($ch, CURLOPT_HTTPHEADER, [
            "Authorization: Bearer " . $accessToken,
            "Content-Type: application/json"
        ]);
        $userInfoResponse = curl_exec($ch);
        $userInfo = json_decode($userInfoResponse, true);
        curl_close($ch);

        if ($userInfo && (isset($userInfo['email']) || isset($userInfo['sub']))) {
            $email = $userInfo['email'] ?? '';
            $name = $userInfo['name'] ?? (($userInfo['given_name'] ?? '') . ' ' . ($userInfo['family_name'] ?? ''));
            $name = trim($name) ?: 'LinkedIn User';

            // 3. Database: Sync user
            try {
                $stmt = $conn->prepare("SELECT id, full_name FROM users WHERE email = ?");
                $stmt->execute([$email]);
                $user = $stmt->fetch();

                if (!$user) {
                    $stmt = $conn->prepare("INSERT INTO users (full_name, email, password) VALUES (?, ?, ?)");
                    $stmt->execute([$name, $email, 'SOCIAL_LOGIN_ONLY']);
                    $userId = $conn->lastInsertId();
                } else {
                    $userId = $user['id'];
                    $name = $user['full_name'];
                }

                $_SESSION['user_id'] = $userId;
                $_SESSION['user_name'] = $name;

                echo "<script>
                    localStorage.setItem('isLoggedIn', 'true');
                    localStorage.setItem('user_name', '" . addslashes($name) . "');
                    localStorage.setItem('user_email', '" . addslashes($email) . "');
                    window.location.href = 'dashboard.html';
                </script>";
                exit();
            } catch (PDOException $e) {
                header("Location: signin.html?error=" . urlencode("Database Error: " . $e->getMessage()));
                exit();
            }
        } else {
            $err = isset($userInfo['message']) ? $userInfo['message'] : json_encode($userInfo);
            header("Location: signin.html?error=" . urlencode("LinkedIn Profile Error: " . $err));
            exit();
        }
    } else {
        $err = $tokenData['error_description'] ?? ($tokenData['error'] ?? "Unknown Token Error");
        header("Location: signin.html?error=" . urlencode("LinkedIn Token Error: " . $err));
        exit();
    }
}

header("Location: signin.html?error=LinkedIn Login Cancelled");
exit();
?>


