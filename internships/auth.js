// Authentication state management
function checkAuthState() {
    const isLoggedIn = localStorage.getItem('isLoggedIn') === 'true';
    const userName = localStorage.getItem('user_name');

    if (isLoggedIn && userName) {
        updateNavForLoggedInUser(userName);
        updateButtonsForLoggedInUser();
    }
}

function updateNavForLoggedInUser(userName) {
    const navActions = document.querySelector('.nav-actions');
    if (navActions) {
        navActions.innerHTML = `
            <div class="user-menu">
                <span class="user-greeting">Hello, ${userName}</span>
                <a href="dashboard.html" class="cart-link">Dashboard</a>
                <button onclick="logout()" class="logout-btn">Logout</button>
            </div>
        `;
    }
}

// Button logic moved to script.js to handle dynamic states (Purchased/Enroll/Cart)
// function updateButtonsForLoggedInUser() { ... }
// function addToCart(button) { ... }

function logout() {
    localStorage.removeItem('isLoggedIn');
    localStorage.removeItem('user_name');
    localStorage.removeItem('user_email');
    window.location.href = 'index.html';
}

// Run auth check when page loads
document.addEventListener('DOMContentLoaded', checkAuthState);

window.handleLogin = function(event) {
    const emailInput = document.getElementById('email');
    const passwordInput = document.getElementById('password');
    
    if (emailInput && passwordInput) {
        const email = emailInput.value;
        const password = passwordInput.value;
        
        if (email === 'admin' && password === '1234') {
            event.preventDefault(); // Stop form submission to login.php
            
            // Mock successful login for testing
            localStorage.setItem('isLoggedIn', 'true');
            localStorage.setItem('user_name', 'Administrator');
            localStorage.setItem('user_email', 'admin@ourfirstcode.com');
            
            // Give all courses to admin
            const allCourses = ["Web Development Internship", "App Development Internship", "Data Science Internship", "Python Full Stack", "UI/UX Design Internship", "Prompt Engineering Internship"];
            localStorage.setItem('purchasedCourses', JSON.stringify(allCourses));
            
            // Redirect to dashboard or previous page
            const redirectUrl = localStorage.getItem('redirectAfterLogin') || 'dashboard.html';
            localStorage.removeItem('redirectAfterLogin');
            window.location.href = redirectUrl;
            
            return false;
        }
    }
    
    // For non-admin, let the form submit to PHP normally
    return true;
};