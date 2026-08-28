<?php
require_once '../db_connect.php';

$certId = isset($_GET['id']) ? trim($_GET['id']) : '';
$certData = null;
$error = null;

if (!empty($certId)) {
    try {
        $stmt = $conn->prepare("
            SELECT c.*, u.full_name 
            FROM certificates c
            JOIN users u ON c.user_id = u.id
            WHERE c.certificate_id = ?
        ");
        $stmt->execute([$certId]);
        $certData = $stmt->fetch(PDO::FETCH_ASSOC);

        if (!$certData) {
            $error = "Certificate not found or invalid.";
        }
    } catch (PDOException $e) {
        $error = "System error. Please try again later.";
    }
}
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Certificate Verification - OurFirstCode</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/remixicon@3.5.0/fonts/remixicon.css" rel="stylesheet">
    <style>
        body {
            font-family: 'Outfit', sans-serif;
            background: #f8fafc;
            color: #334155;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .verify-container {
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.05);
            max-width: 500px;
            width: 90%;
            text-align: center;
        }
        .logo {
            width: 80px;
            margin-bottom: 20px;
        }
        h1 {
            font-size: 1.8rem;
            color: #0f172a;
            margin-bottom: 30px;
        }
        .status-icon {
            font-size: 4rem;
            margin-bottom: 15px;
        }
        .valid-icon { color: #10b981; }
        .invalid-icon { color: #ef4444; }
        .cert-details {
            text-align: left;
            background: #f1f5f9;
            padding: 20px;
            border-radius: 12px;
            margin-top: 20px;
        }
        .detail-row {
            margin-bottom: 15px;
        }
        .detail-label {
            font-size: 0.85rem;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 5px;
        }
        .detail-value {
            font-size: 1.1rem;
            font-weight: 600;
            color: #0f172a;
        }
        .search-box {
            margin-top: 20px;
            display: flex;
            gap: 10px;
        }
        .search-box input {
            flex: 1;
            padding: 12px 15px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            font-family: inherit;
        }
        .search-box button {
            background: #4361ee;
            color: white;
            border: none;
            padding: 0 20px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
        }
    </style>
</head>
<body>

<div class="verify-container">
    <h1>Certificate Verification</h1>

    <?php if (empty($certId)): ?>
        <i class="ri-shield-check-line status-icon" style="color: #4361ee;"></i>
        <p>Enter a Certificate ID below to verify its authenticity.</p>
    <?php elseif ($error): ?>
        <i class="ri-close-circle-line status-icon invalid-icon"></i>
        <h2 style="color: #ef4444; margin-bottom: 10px;">Invalid Certificate</h2>
        <p><?php echo htmlspecialchars($error); ?></p>
    <?php else: ?>
        <i class="ri-checkbox-circle-fill status-icon valid-icon"></i>
        <h2 style="color: #10b981; margin-bottom: 10px;">Verified Authentic</h2>
        <p>This certificate was officially issued by OurFirstCode.</p>
        
        <div class="cert-details">
            <div class="detail-row">
                <div class="detail-label">Issued To</div>
                <div class="detail-value"><?php echo htmlspecialchars($certData['full_name']); ?></div>
            </div>
            <div class="detail-row">
                <div class="detail-label">Internship Role</div>
                <div class="detail-value"><?php echo htmlspecialchars($certData['course_name']); ?> Intern</div>
            </div>
            <div class="detail-row">
                <div class="detail-label">Duration</div>
                <div class="detail-value">
                    <?php echo date('d M Y', strtotime($certData['start_date'])); ?> - 
                    <?php echo date('d M Y', strtotime($certData['end_date'])); ?>
                </div>
            </div>
            <div class="detail-row">
                <div class="detail-label">Certificate ID</div>
                <div class="detail-value" style="font-family: monospace;"><?php echo htmlspecialchars($certData['certificate_id']); ?></div>
            </div>
        </div>
    <?php endif; ?>

    <form method="GET" action="verify.php" class="search-box">
        <input type="text" name="id" placeholder="e.g. OFC-2026-ABCD..." value="<?php echo htmlspecialchars($certId); ?>" required>
        <button type="submit">Verify</button>
    </form>
</div>

</body>
</html>
