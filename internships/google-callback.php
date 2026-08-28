<?php
session_start();
require_once '../db_connect.php';

// REPLACE THESE WITH YOUR KEYS
$clientID = '835049657784-88fneb1oojeg1qbq9kaatn78ob7pnra9.apps.googleusercontent.com';
$clientSecret = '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';
$redirectUri = '/internships/google-callback.php';

if (isset($_GET['code'])) {
    $code = $_GET['code'];

    // 1. Exchange Code for Access Token
    $tokenUrl = "https://oauth2.googleapis.com/token";
    $params = [
        'code' => $code,
        'client_id' => $clientID,
        'client_secret' => $clientSecret,
        'redirect_uri' => $redirectUri,
        'grant_type' => 'authorization_code'
    ];

    $ch = curl_init($tokenUrl);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, http_build_query($params));
    $response = curl_exec($ch);
    curl_close($ch);

    $tokenData = json_decode($response, true);

    if (isset($tokenData['access_token'])) {
        $accessToken = $tokenData['access_token'];

        // 2. Get User Info from Google
        // Using a proper header for authorization
        $userInfoUrl = "https://www.googleapis.com/oauth2/v2/userinfo";
        $opts = [
            'http' => [
                'method' => 'GET',
                'header' => "Authorization: Bearer $accessToken\r\n"
            ]
        ];
        $context = stream_context_create($opts);
        $userInfo = json_decode(file_get_contents($userInfoUrl, false, $context), true);

        if (isset($userInfo['email'])) {
            $email = $userInfo['email'];
            $fullName = $userInfo['name'];

            // 3. Database Sync: Insert or Ignore (handles existing users)
            $stmt = $conn->prepare("INSERT IGNORE INTO users (full_name, email, password) VALUES (?, ?, ?)");
            $stmt->execute([$fullName, $email, 'google_authenticated']);

            // 4. Fetch the final user data (whether new or existing)
            $stmt = $conn->prepare("SELECT id, full_name FROM users WHERE email = ?");
            $stmt->execute([$email]);
            $userData = $stmt->fetch();

            if ($userData) {
                // 5. Set PHP Session
                $_SESSION['user_id'] = $userData['id'];
                $_SESSION['user_name'] = $userData['full_name'];

                // 6. Sync to Client-side Storage and Redirect
                echo "<script>
                    localStorage.setItem('isLoggedIn', 'true');
                    localStorage.setItem('user_name', '" . addslashes($userData['full_name']) . "');
                    localStorage.setItem('user_email', '" . addslashes($email) . "');
                    window.location.href = 'dashboard.html';
                </script>";
                exit();
            }
        }
    }
}

// Fallback error redirection
header("Location: signin.html?error=Google Login Failed");
exit();
?>

