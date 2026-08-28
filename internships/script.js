document.addEventListener('DOMContentLoaded', () => {
    const menuBtn = document.querySelector('.mobile-menu-btn');
    const desktopNav = document.querySelector('.desktop-nav');
    const navActions = document.querySelector('.nav-actions');
    const header = document.querySelector('header');

    if (menuBtn) {
        menuBtn.addEventListener('click', () => {
            // Toggle a class on the header to show/hide mobile menu
            header.classList.toggle('nav-open');

            // Prevent body scroll when menu is open
            if (header.classList.contains('nav-open')) {
                document.body.style.overflow = 'hidden';
            } else {
                document.body.style.overflow = '';
            }
        });
    }

    // Mobile Sidebar Filter Toggle
    window.toggleMobileFilters = function() {
        const sidebar = document.getElementById('sidebar-filters');
        const overlay = document.getElementById('filter-overlay');
        if (!sidebar || !overlay) return;

        sidebar.classList.toggle('active');
        overlay.classList.toggle('active');

        if (sidebar.classList.contains('active')) {
            document.body.style.overflow = 'hidden';
        } else {
            document.body.style.overflow = '';
        }
    };

    // Dropdown Toggle Logic (Click instead of Hover)
    const dropdownTrigger = document.querySelector('.dropdown-trigger');
    const navDropdown = document.querySelector('.nav-dropdown');
    const profileHeader = document.querySelector('.user-profile-header');

    if (dropdownTrigger && navDropdown) {
        dropdownTrigger.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            navDropdown.classList.toggle('active');
            if (profileHeader) profileHeader.classList.remove('active');
        });
    }

    if (profileHeader) {
        profileHeader.addEventListener('click', (e) => {
            e.stopPropagation();
            profileHeader.classList.toggle('active');
            if (navDropdown) navDropdown.classList.remove('active');
        });
    }

    // Close dropdowns when clicking outside
    document.addEventListener('click', () => {
        if (navDropdown) navDropdown.classList.remove('active');
        if (profileHeader) profileHeader.classList.remove('active');
    });

    // Run session checks
    if (window.location.pathname.includes('dashboard.html')) {
        syncMyApplications();
    } else {
        checkNavbarSession();
    }

    // Contact Form Handler
    const contactForm = document.querySelector('.contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            e.preventDefault();
            const btn = this.querySelector('button.contact-submit');
            const originalText = btn.textContent;
            btn.textContent = "Sending...";
            btn.disabled = true;

            const formData = new FormData(this);
            fetch('contact-process.php', {
                method: 'POST',
                body: formData
            })
            .then(r => r.json())
            .then(data => {
                alert(data.message);
                if (data.status === 'success') {
                    contactForm.reset();
                }
                btn.textContent = originalText;
                btn.disabled = false;
            })
            .catch(() => {
                alert("Something went wrong. Please check your network connection.");
                btn.textContent = originalText;
                btn.disabled = false;
            });
        });
    }
});

/* --- Authentication Simulation (No PHP Server) --- */

function handleLogin(event) {
    const email = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value;

    // --- CLIENT-SIDE SUPERUSER BYPASS REMOVED ---
    // The bypass is now handled by the PHP backend in login.php
    // to ensure proper session variables are set.
    // --------------------------------------------

    console.log('Logging in via server...');
    return true;
}

function handleRegister(event) {
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirm_password').value;

    if (password !== confirmPassword) {
        event.preventDefault();
        alert("Passwords do not match!");
        return false;
    }
    console.log('Registering...');
    return true;
}

// Open Application Modal
function handleInternshipAction(name, id) {
    const isLoggedIn = localStorage.getItem('isLoggedIn') === 'true';
    if (!isLoggedIn) {
        localStorage.setItem('redirectAfterLogin', window.location.href);
        window.location.href = 'signin.html';
        return;
    }

    CartManager.addToCart(id);
    window.location.href = 'cart.html';
}

function createApplicationModal(name, id) {
    const existing = document.getElementById('app-modal');
    if (existing) existing.remove();

    const modal = document.createElement('div');
    modal.id = 'app-modal';
    modal.className = 'modal-overlay active';
    modal.onclick = (e) => { if (e.target === modal) toggleModal(false); };

    modal.innerHTML = `
        <div class="application-modal">
            <button class="close-modal" onclick="toggleModal(false)">&times;</button>
            <div class="modal-header">
                <h2>Apply for ${name}</h2>
                <p>Complete your application to get started.</p>
            </div>
            <form class="apply-form" onsubmit="handleApply(event, '${name}', '${id}')" id="main-apply-form">
                <div class="form-group">
                    <label>Full Name</label>
                    <input type="text" id="apply-name" value="${localStorage.getItem('user_name') || ''}" required>
                </div>
                <div class="form-group">
                    <label>Email Address</label>
                    <input type="email" id="apply-email" value="${localStorage.getItem('user_email') || ''}" required>
                </div>
                <div class="form-group">
                    <label>Phone Number</label>
                    <input type="tel" id="apply-phone" placeholder="Enter your mobile number" required>
                </div>
                <div class="form-group">
                    <label>Academic Year</label>
                    <select id="apply-year" required>
                        <option value="">Select Year</option>
                        <option>1st Year</option>
                        <option>2nd Year</option>
                        <option>3rd Year</option>
                        <option>4th Year</option>
                        <option>Passed Out</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Resume / CV</label>
                    <div class="file-upload-wrapper" onclick="document.getElementById('apply-resume').click()">
                        <i class="ri-upload-cloud-2-line"></i>
                        <p id="file-label">Click here to upload your Resume (PDF/DOCX)</p>
                        <div id="file-name" class="file-name-display"></div>
                    </div>
                    <input type="file" id="apply-resume" style="display: none;" accept=".pdf,.doc,.docx" onchange="updateFileName(this)">
                </div>
                <button type="submit" class="btn btn-primary auth-btn" id="apply-btn" style="width: 100%; padding: 14px; margin-top: 10px;">Submit Application</button>
            </form>
        </div>
    `;

    document.body.appendChild(modal);
}

function updateFileName(input) {
    if (input.files && input.files[0]) {
        document.getElementById('file-name').textContent = input.files[0].name;
        document.getElementById('file-label').textContent = "File selected!";
    }
}

function toggleModal(show) {
    const modal = document.getElementById('app-modal');
    if (modal) {
        if (show) modal.classList.add('active');
        else modal.classList.remove('active');
    }
}

function handleApply(event, name, id) {
    event.preventDefault();
    const btn = document.getElementById('apply-btn');
    const originalText = btn.textContent;
    btn.textContent = "Submitting...";
    btn.disabled = true;

    // Use actual FormData for file & data
    const formData = new FormData();
    formData.append('name', document.getElementById('apply-name').value);
    formData.append('email', document.getElementById('apply-email').value);
    formData.append('phone', document.getElementById('apply-phone').value);
    formData.append('year', document.getElementById('apply-year').value);
    
    const resumeInput = document.getElementById('apply-resume');
    if (resumeInput.files && resumeInput.files[0]) {
        formData.append('resume', resumeInput.files[0]);
    }
    
    formData.append('course_id', id);
    formData.append('course_name', name);

    fetch('apply-process.php', {
        method: 'POST',
        body: formData
    })
    .then(r => r.json())
    .then(data => {
        if(data.status === 'success') {
            alert(data.message);
            toggleModal(false);
            window.location.href = 'dashboard.html';
        } else {
            alert("Error: " + data.message);
            btn.textContent = originalText;
            btn.disabled = false;
        }
    })
    .catch(e => {
        console.error(e);
        alert("Something went wrong. Please check your network connection.");
        btn.textContent = originalText;
        btn.disabled = false;
    });
}


function syncMyApplications() {
    const dashboardMain = document.getElementById('dashboard');
    if (!dashboardMain) return;

    fetch('get-applications.php')
    .then(r => r.json())
    .then(apps => {
        if (!apps || apps.length === 0) return;

        let appsSection = document.getElementById('my-applications-section');
        if (!appsSection) {
            appsSection = document.createElement('div');
            appsSection.id = 'my-applications-section';
            appsSection.style.marginTop = '40px';
            appsSection.innerHTML = `
                <h3 class="section-title-dash" style="margin-bottom: 20px;">My Applications</h3>
                <div id="apps-list" style="display: flex; flex-direction: column; gap: 16px;"></div>
            `;
            dashboardMain.appendChild(appsSection);
        }

        const list = document.getElementById('apps-list');
        if (list) {
            list.innerHTML = apps.map(app => `
                <div style="background: white; border: 1px solid #e2e8f0; padding: 20px; border-radius: 16px; display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <h4 style="margin-bottom: 4px; font-weight: 600;">${app.name}</h4>
                        <p style="font-size: 0.85rem; color: #64748b;">Applied on: ${app.date}</p>
                    </div>
                    <div style="background: #f0fdf4; color: #16a34a; padding: 6px 12px; border-radius: 9999px; font-size: 0.8rem; font-weight: 600;">
                        ${app.status}
                    </div>
                </div>
            `).join('');
        }
    })
    .catch(console.error);
}




function handleSocialLogin(provider) {
    if (provider === 'Google') {
        const clientID = '835049657784-88fneb1oojeg1qbq9kaatn78ob7pnra9.apps.googleusercontent.com';
        const redirectUri = '/internships/google-callback.php';
        const scope = 'https://www.googleapis.com/auth/userinfo.profile https://www.googleapis.com/auth/userinfo.email';
        
        const googleAuthUrl = `https://accounts.google.com/o/oauth2/v2/auth?client_id=${clientID}&redirect_uri=${encodeURIComponent(redirectUri)}&response_type=code&scope=${encodeURIComponent(scope)}&access_type=offline&prompt=consent`;
        
        // Redirect to Google
        window.location.href = googleAuthUrl;
    } else if (provider === 'LinkedIn') {
        const clientID = '86zf0apyenrh3e';
        const redirectUri = '/internships/linkedin-callback.php';
        const scope = 'openid profile email';
        
        const linkedinAuthUrl = `https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id=${clientID}&redirect_uri=${encodeURIComponent(redirectUri)}&scope=${encodeURIComponent(scope)}`;
        
        // Redirect to LinkedIn
        window.location.href = linkedinAuthUrl;
    } else {
        // Other social simulation
        const mockEmail = `social_user@${provider.toLowerCase()}.com`;
        const mockName = "Social User"; 

        localStorage.setItem('user_name', mockName);
        localStorage.setItem('user_email', mockEmail);
        localStorage.setItem('isLoggedIn', 'true');
        window.location.href = 'dashboard.html';
    }
}

function handleLogout() {
    localStorage.clear();
    window.location.href = 'logout.php';
}

function checkDashboardSession() {
    const user = localStorage.getItem('user_name');
    if (!user) {
        window.location.href = 'signin.html';
    } else {
        // Update Dashboard User Name
        const nameElements = document.querySelectorAll('.user-name, h2'); // Getting all places where name might be
        // Specific updates
        const headerName = document.querySelector('.user-profile-header .user-name');
        if (headerName) headerName.innerHTML = `${user} <i class="ri-arrow-down-s-line"></i>`;

        const welcomeName = document.querySelector('.welcome-text h2');
        if (welcomeName) welcomeName.textContent = user;

        // Initials
        const initials = user.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase();
        const avatars = document.querySelectorAll('.avatar-circle-sm, .avatar-circle-lg');
        avatars.forEach(el => el.textContent = initials);

        // Update dropdown name
        const dropdownName = document.querySelector('.dropdown-name');
        if (dropdownName) dropdownName.textContent = user;

        // Update mobile name
        const mobileName = document.getElementById('mobile-user-name');
        if (mobileName) mobileName.textContent = user;
    }
}

function checkNavbarSession() {
    const user = localStorage.getItem('user_name');
    const navActions = document.querySelector('.nav-actions');

    if (user && navActions) {
        const initials = user.split(' ').map(n => n[0]).join('').substring(0, 2).toUpperCase();
        
        navActions.innerHTML = `
            <div class="user-nav-profile" style="display: flex; align-items: center; gap: 12px; background: rgba(255,255,255,0.08); padding: 6px 16px; border-radius: 50px; border: 1px solid rgba(255,255,255,0.15); transition: all 0.3s ease;">
                <div class="avatar-circle-sm" style="width: 32px !important; height: 32px !important; font-size: 0.8rem !important; background: linear-gradient(135deg, #4361ee, #4895ef) !important; border: none !important; display: flex; align-items: center; justify-content: center; border-radius: 50%; color: white; font-weight: 600;">${initials}</div>
                <span style="color: #ffffff; font-weight: 600; font-size: 0.95rem; max-width: 150px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;" title="${user}">${user}</span>
                <div style="width: 1px; height: 20px; background: rgba(255,255,255,0.2); margin: 0 5px;"></div>
                <a href="dashboard.html" title="Go to Dashboard" style="color: #ffffff; font-size: 1.2rem; display: flex; align-items: center; text-decoration: none; transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.1)'" onmouseout="this.style.transform='scale(1)'"><i class="ri-dashboard-line"></i></a>
                <a href="#" onclick="handleLogout()" title="Logout" style="color: #ffffff; opacity: 0.7; font-size: 1.2rem; display: flex; align-items: center; margin-left: 8px; text-decoration: none; transition: opacity 0.2s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.7'"><i class="ri-logout-box-line"></i></a>
            </div>
        `;
        
        // Adjust gap for desktop-nav to prevent overlap if logged in
        const desktopNav = document.querySelector('.desktop-nav');
        if (desktopNav) {
            desktopNav.style.gap = '25px';
        }
    }
}


// Run session checks on page load
document.addEventListener('DOMContentLoaded', () => {
    // Check if we are on dashboard
    if (window.location.pathname.includes('dashboard.html')) {
        checkDashboardSession();
        syncUserEnrollments(); // Add this line!
    }
    // Check if we are on index (or any page with navbar)
    checkNavbarSession();
});

// Fetch enrollments from DB and update UI
function syncUserEnrollments() {
    fetch('get-enrollments.php')
    .then(r => r.json())
    .then(res => {
        const userName = localStorage.getItem('user_name');
        let enrollments = [];

        if (res.status === 'success' && res.data) {
            enrollments = res.data;
        }

        // --- ADMIN TEST DEMO ---
        // If logged in as Admin and no real courses found, inject a demo course for testing UI/UX
        if (userName === 'Administrator' && enrollments.length === 0) {
            enrollments = [{
                course_id: 'demo-vlsi-01',
                course_name: 'Available Internships Bundle',
                date: new Date().toISOString().split('T')[0]
            }];
        }

        // Update localStorage for button state synchronization
        const purchased = enrollments.map(e => e.course_id);
        localStorage.setItem('purchasedCourses', JSON.stringify(purchased));
        
        // Update Dashboard Counters if they exist
        const enrolledCount = document.querySelector('.stat-card:nth-child(1) .stat-number');
        const activeCount = document.querySelector('.stat-card:nth-child(2) .stat-number');
        
        if (enrolledCount) enrolledCount.textContent = enrollments.length;
        if (activeCount) activeCount.textContent = enrollments.length;

        // Render the actual course cards in both locations
        renderEnrolledCourses(enrollments);

        // Update "Enroll Now" buttons to "Start Learning"
        CartManager.updateButtons();
    })
    .catch(err => {
        console.error('Enrollment Sync Error:', err);
        // Fallback for Admin even on network error
        if (localStorage.getItem('user_name') === 'Administrator') {
            renderEnrolledCourses([{
                course_id: 'demo-vlsi-01',
                course_name: 'Available Internships Bundle',
                date: new Date().toISOString().split('T')[0]
            }]);
        }
    });
}

function renderEnrolledCourses(courses) {
    const tabContainer = document.getElementById('courses');
    const dashboardContainer = document.getElementById('in-progress-container');

    // 1. Render for the Enrolled Courses Tab
    if (tabContainer) {
        // Clear previous content
        tabContainer.innerHTML = '<h3 class="section-title-dash">Enrolled Courses</h3>';
        
        if (courses.length === 0) {
            tabContainer.innerHTML += '<p style="margin-top: 20px; color: #64748b;">You have not enrolled in any professional programs yet.</p>';
        } else {
            const wrapper = document.createElement('div');
            wrapper.style.cssText = "display: flex; flex-direction: column; gap: 20px; margin-top: 25px;";
            
            courses.forEach(course => {
                const card = document.createElement('div');
                card.className = 'course-progress-card';
                card.innerHTML = `
                    <div class="course-img-placeholder">
                        <img src="https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=600&q=80" alt="Tech" style="width:100%; height:100%; object-fit:cover;">
                    </div>
                    <div class="course-info" style="flex: 1;">
                        <h4 style="margin-bottom: 5px; font-weight: 700; color: #1e293b;">${course.course_name}</h4>
                        <p style="color: #64748b; font-size: 0.85rem;">Enrolled: ${new Date(course.date).toLocaleDateString('en-IN', {day: 'numeric', month: 'short', year: 'numeric'})}</p>
                        <div style="margin-top: 15px;">
                            <a href="course-player.html?course=${encodeURIComponent(course.course_name)}&v=2" class="btn-primary" style="padding: 10px 24px; border-radius: 8px; font-size: 0.9rem; text-decoration: none; display: inline-block; background: #4361ee; color: white; font-weight: 700; box-shadow: 0 4px 12px rgba(67, 97, 238, 0.2);">Start Learning</a>
                        </div>
                    </div>
                `;
                wrapper.appendChild(card);
            });
            tabContainer.appendChild(wrapper);
        }
    }

    // 2. Render for the Dashboard Home "In Progress" Section
    if (dashboardContainer) {
        if (courses.length === 0) {
            dashboardContainer.innerHTML = '<p style="color: #64748b; font-style: italic;">No active enrollments found.</p>';
        } else {
            const recent = courses.slice(0, 3);
            dashboardContainer.innerHTML = recent.map(course => `
                <div class="course-progress-card" style="margin-bottom: 16px;">
                    <div class="course-img-placeholder">
                        <img src="https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=600&q=80" alt="Tech" style="width:100%; height:100%; object-fit:cover;">
                    </div>
                    <div class="course-info" style="flex: 1;">
                        <h4 style="font-weight: 700;">${course.course_name}</h4>
                        <div style="margin-top: 10px; display: flex; align-items: center; justify-content: space-between;">
                            <span style="font-size: 0.8rem; color: #64748b;">Ready to begin</span>
                            <a href="course-player.html?course=${encodeURIComponent(course.course_name)}&v=2" style="color: #4361ee; font-weight: 700; font-size: 0.85rem; text-decoration: none;">Continue <i class="ri-arrow-right-line"></i></a>
                        </div>
                        <div style="height: 6px; background: #eff6ff; border-radius: 10px; overflow: hidden; margin-top: 8px;">
                            <div style="width: 5%; height: 100%; background: #4361ee; border-radius: 10px;"></div>
                        </div>
                    </div>
                </div>
            `).join('');
        }
    }
}


// Dashboard Tab Switching
function switchTab(event, sectionId) {
    if (event) event.preventDefault(); // Handle cases where simulated click passes null event

    // Save state
    localStorage.setItem('activeDashboardTab', sectionId);

    // Close any open dropdowns
    const navDropdown = document.querySelector('.nav-dropdown');
    if (navDropdown) navDropdown.classList.remove('active');

    // Remove active class from all sidebar and bottom nav items
    const items = document.querySelectorAll('.sidebar-item, .bottom-nav-item');
    items.forEach(item => item.classList.remove('active'));

    // Highlight the correct desktop sidebar item
    const activeSidebarLink = document.querySelector(`.sidebar-item[onclick*="'${sectionId}'"]`);
    if (activeSidebarLink) {
        activeSidebarLink.classList.add('active');
    }

    // Highlight the correct mobile bottom nav item
    const activeBottomLink = document.querySelector(`.bottom-nav-item[onclick*="'${sectionId}'"]`);
    if (activeBottomLink) {
        activeBottomLink.classList.add('active');
    }

    // Hide all content sections
    const sections = document.querySelectorAll('.content-section');
    sections.forEach(section => {
        section.style.display = 'none';
    });

    // Show the target section
    const target = document.getElementById(sectionId);
    if (target) {
        target.style.display = 'block';

        // Load content dynamically if needed
        if (sectionId === 'video-lessons') {
            loadVideos();
        } else if (sectionId === 'my-certificates') {
            loadCertificates();
        }
    }
}

const emptyStateHtml = `
    <div style="grid-column: 1/-1; display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; background: white; padding: 30px; border-radius: 16px; border: 1px solid #e2e8f0;">
        <!-- Left: Image -->
        <div>
            <img src="Duplicate_template.png" alt="Demo Certificate" style="width: 100%; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #cbd5e1;">
            <p style="text-align: center; color: #64748b; font-size: 0.85rem; margin-top: 10px; font-style: italic;">Sample Certificate Preview</p>
        </div>
        
        <!-- Right: Text -->
        <div>
            <h3 style="font-size: 1.5rem; color: #0f172a; margin-bottom: 15px;">Earn Your Official Certificate</h3>
            <p style="color: #475569; margin-bottom: 20px; line-height: 1.6;">Complete your internship courses to unlock your personalized, verified credential. Here is what you get:</p>
            
            <ul style="list-style: none; padding: 0; display: flex; flex-direction: column; gap: 16px;">
                <li style="display: flex; align-items: flex-start; gap: 12px;">
                    <i class="ri-shield-check-fill" style="color: #10b981; font-size: 1.4rem; margin-top: -2px;"></i>
                    <div>
                        <strong style="color: #1e293b; display: block; margin-bottom: 4px;">ISO Certified & Verified</strong>
                        <span style="color: #64748b; font-size: 0.9rem;">Industry-recognized credential with a dedicated verification portal.</span>
                    </div>
                </li>
                <li style="display: flex; align-items: flex-start; gap: 12px;">
                    <i class="ri-fingerprint-line" style="color: #4361ee; font-size: 1.4rem; margin-top: -2px;"></i>
                    <div>
                        <strong style="color: #1e293b; display: block; margin-bottom: 4px;">Unique Certificate ID</strong>
                        <span style="color: #64748b; font-size: 0.9rem;">Each certificate has a globally unique ID to prove its authenticity.</span>
                    </div>
                </li>
                <li style="display: flex; align-items: flex-start; gap: 12px;">
                    <i class="ri-linkedin-box-fill" style="color: #0077b5; font-size: 1.4rem; margin-top: -2px;"></i>
                    <div>
                        <strong style="color: #1e293b; display: block; margin-bottom: 4px;">Easily Shareable</strong>
                        <span style="color: #64748b; font-size: 0.9rem;">Add it directly to your LinkedIn profile with one click.</span>
                    </div>
                </li>
            </ul>
        </div>
    </div>
`;

async function loadCertificates() {
    const container = document.getElementById('my-certificates-container');
    if (!container) return;

    try {
        const response = await fetch('get-certificates.php');
        const res = await response.json();

        if (res.status === 'success' && res.data.length > 0) {
            container.innerHTML = res.data.map(cert => `
                <div style="background: white; border: 1px solid #e2e8f0; border-radius: 12px; padding: 20px; display: flex; flex-direction: column; gap: 15px;">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                        <div>
                            <h4 style="color: #1e293b; font-size: 1.1rem; margin-bottom: 5px;">${cert.course_name} Intern</h4>
                            <p style="color: #64748b; font-size: 0.85rem; font-family: monospace;">ID: ${cert.certificate_id}</p>
                        </div>
                        <div style="background: #ecfdf5; color: #10b981; padding: 5px 10px; border-radius: 6px; font-size: 0.75rem; font-weight: 700; display: flex; align-items: center; gap: 5px;">
                            <i class="ri-checkbox-circle-fill"></i> Verified
                        </div>
                    </div>
                    <div style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #64748b; padding-top: 10px; border-top: 1px solid #f1f5f9;">
                        <span>Issued: ${new Date(cert.issued_at).toLocaleDateString()}</span>
                        <a href="verify.php?id=${cert.certificate_id}" target="_blank" style="color: #4361ee; font-weight: 600; text-decoration: none; display: flex; align-items: center; gap: 5px;">
                            View Details <i class="ri-external-link-line"></i>
                        </a>
                    </div>
                </div>
            `).join('');
        } else {
            container.innerHTML = emptyStateHtml;
        }
    } catch (e) {
        container.innerHTML = emptyStateHtml;
    }
}

function loadVideos() {
    const container = document.getElementById('lessons-container');
    if (!container) return;

    // Get the courses the user has actually enrolled in
    const purchasedCourses = JSON.parse(localStorage.getItem('purchasedCourses') || '[]');

    fetch('api_videos.php')
        .then(res => res.json())
        .then(data => {
            if (!data || data.length === 0) {
                container.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: #64748b;">No lessons uploaded yet by the admin.</div>';
                return;
            }

            // Filter videos to only show those belonging to courses the user has purchased
            // If the user is an Admin, we show everything for testing.
            const isAdmin = localStorage.getItem('user_name') === 'Administrator';
            const visibleVideos = data.filter(v => isAdmin || purchasedCourses.includes(v.internship_id));

            if (visibleVideos.length === 0) {
                container.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: #64748b;">Enroll in an internship to see your lessons here!</div>';
                return;
            }

            // Group videos by internship_id
            const groups = {};
            visibleVideos.forEach(v => {
                const id = v.internship_id || 'Other Lessons';
                if (!groups[id]) groups[id] = [];
                groups[id].push(v);
            });

            let fullHtml = '';
            for (const [courseId, videos] of Object.entries(groups)) {
                // Human-friendly title conversion (e.g. course-promptengineering -> PROMPT ENGINEERING)
                const displayTitle = courseId.replace('course-', '').replace(/-/g, ' ').toUpperCase();
                
                fullHtml += `
                    <div style="grid-column: 1/-1; margin-top: 30px; margin-bottom: 15px;">
                        <h2 style="font-size: 1.4rem; color: #1e293b; border-left: 4px solid #4361ee; padding-left: 15px; font-weight: 800;">${displayTitle}</h2>
                    </div>
                `;

                fullHtml += videos.map(v => {
                    let embedUrl = v.video_url;
                    if (embedUrl.includes('youtube.com/watch?v=')) {
                        embedUrl = embedUrl.replace('watch?v=', 'embed/');
                    } else if (embedUrl.includes('youtu.be/')) {
                        embedUrl = embedUrl.replace('youtu.be/', 'youtube.com/embed/');
                    }

                    return `
                        <div class="video-card" style="background: white; border-radius: 16px; border: 1px solid #e2e8f0; overflow: hidden; transition: transform 0.3s ease; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);">
                            <div style="position: relative; padding-bottom: 56.25%; height: 0; background: #000;">
                                <iframe src="${embedUrl}" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;" frameborder="0" allowfullscreen></iframe>
                            </div>
                            <div style="padding: 20px;">
                                <h3 style="font-size: 1.1rem; font-weight: 700; color: #1e293b; margin-bottom: 8px;">${v.title}</h3>
                                <p style="font-size: 0.9rem; color: #64748b; line-height: 1.6;">${v.description || ''}</p>
                            </div>
                        </div>
                    `;
                }).join('');
            }
            container.innerHTML = fullHtml;
        })
        .catch(err => {
            console.error(err);
            container.innerHTML = '<div style="color: red; padding: 20px; font-weight: 500; text-align: center; grid-column: 1/-1;">Connection Error. Please check your internet.</div>';
        });
}

// Initialize Dashboard State
document.addEventListener('DOMContentLoaded', () => {
    // Only run this if we are on the dashboard
    if (document.getElementById('dashboard')) {
        // 1. Check URL Parameters first (for jumping from other pages like course-player)
        const params = new URLSearchParams(window.location.search);
        const tabParam = params.get('tab');
        
        // 2. Check localStorage (for persistence within the session)
        const savedTab = localStorage.getItem('activeDashboardTab');
        
        // Priority: URL Param > Saved Tab > Default Dashboard
        const targetTab = tabParam || savedTab || 'dashboard';
        
        switchTab(null, targetTab);
    }
});

// Settings Sub-tab Switching
function switchSettingsTab(event, tabId) {
    if (event) event.preventDefault();

    // Remove active class from all settings tabs
    const tabs = document.querySelectorAll('.settings-tabs a');
    tabs.forEach(tab => tab.classList.remove('active'));

    // Add active class to clicked tab
    if (event && event.currentTarget) {
        event.currentTarget.classList.add('active');
    }

    // Hide all settings sub-sections
    const sections = document.querySelectorAll('.settings-sub-section');
    sections.forEach(section => {
        section.style.display = 'none';
    });

    // Show the target sub-section
    const target = document.getElementById(tabId);
    if (target) {
        target.style.display = 'block';
    }
}

// Mobile Sidebar Toggle
function toggleSidebar() {
    const sidebar = document.querySelector('.sidebar');
    if (sidebar) {
        sidebar.classList.toggle('open');
    }
}

// Search Functionality
function handleSearch(query) {
    query = query.toLowerCase();

    // Elements to search through (stat cards, course cards, list items)
    const searchableElements = document.querySelectorAll('.stat-card, .course-progress-card, .sidebar-item');

    searchableElements.forEach(element => {
        const text = element.textContent.toLowerCase();
        if (text.includes(query)) {
            element.style.display = '';
            // If it's a sidebar item, we might need to be careful not to hide parent containers if we were searching nested items, 
            // but for now simple display toggling is enough for visual feedback.
        } else {
            element.style.display = 'none';
        }
    });

    // If query is empty, reset everything
    if (query === '') {
        searchableElements.forEach(element => {
            element.style.display = '';
        });
    }
}

// Cart Functionality
// Cart Functionality
const CartManager = {
    getCart: () => JSON.parse(localStorage.getItem('cart') || '[]'),

    saveCart: (cart) => localStorage.setItem('cart', JSON.stringify(cart)),

    addToCart: (courseId) => {
        const cart = CartManager.getCart();

        // Check if already in cart
        if (cart.find(item => item.id === courseId)) {
            window.location.href = 'cart.html';
            return;
        }

        // Find course card in DOM to scrape details
        const card = document.querySelector(`[data-id="${courseId}"]`);
        if (!card) {
            console.error('Course card not found');
            return;
        }

        // Flexible Scraping
        const titleEl = card.querySelector('h3');
        const imageEl = card.querySelector('img');
        const instructorEl = card.querySelector('.instructor span:last-child');
        const priceEl = card.querySelector('.current-price') || card.querySelector('.price');
        const originalPriceEl = card.querySelector('.original-price');
        const metaEl = card.querySelector('.card-meta');
        const ratingEl = card.querySelector('.rating');

        const item = {
            id: courseId,
            title: titleEl ? titleEl.textContent : 'Unknown Course',
            image: imageEl ? imageEl.src : 'favicon_white-removebg-preview.png',
            instructor: instructorEl ? instructorEl.textContent : 'OurFirstCode Technologies',
            price: priceEl ? priceEl.textContent : '₹0.00',
            originalPrice: originalPriceEl ? originalPriceEl.textContent : (priceEl ? priceEl.textContent : '₹0.00'),
            meta: metaEl ? metaEl.innerHTML : '',
            rating: ratingEl ? ratingEl.innerHTML : ''
        };

        cart.push(item);
        CartManager.saveCart(cart);

        // Update button immediately
        CartManager.updateButtons();

        // Optional: Show feedback
        const btn = card.querySelector('a.btn, a.action-btn');
        if (btn) {
            // We use a flag to prevent double-text issues if multiple rapid clicks or re-renders happen
            if (btn.textContent !== 'Added!') {
                const originalText = btn.textContent;
                btn.textContent = 'Added!';
                setTimeout(() => {
                    CartManager.updateButtons();
                }, 1000);
            }
        }
    },

    removeFromCart: (courseId) => {
        let cart = CartManager.getCart();
        cart = cart.filter(item => item.id !== courseId);
        CartManager.saveCart(cart);
        CartManager.renderCart();
    },

    renderCart: () => {
        const container = document.getElementById('cart-items-container');
        if (!container) return;

        const cart = CartManager.getCart();

        // Ensure the empty message element exists
        let emptyMsg = container.querySelector('.empty-cart-message');
        if (!emptyMsg) {
            emptyMsg = document.createElement('div');
            emptyMsg.className = 'empty-cart-message';
            emptyMsg.style.display = 'none';
            emptyMsg.style.textAlign = 'center';
            emptyMsg.style.padding = '2rem';
            emptyMsg.innerHTML = `
                <h3>Your cart is empty</h3>
                <p>Browse our internships and add some to get started!</p>
                <a href="internship.html" class="btn btn-primary" style="margin-top: 1rem;">Browse Internships</a>
             `;
            container.appendChild(emptyMsg);
        }

        // Clear only cart items, keep empty message
        const items = container.querySelectorAll('.cart-item');
        items.forEach(item => item.remove());

        if (cart.length === 0) {
            emptyMsg.style.display = 'block';
            const headerP = document.querySelector('.cart-header p');
            if (headerP) headerP.textContent = 'Your cart is empty';
            CartManager.updateSummary();
            return;
        }

        emptyMsg.style.display = 'none';
        const headerP = document.querySelector('.cart-header p');
        if (headerP) headerP.textContent = `You have ${cart.length} items in your cart`;

        cart.forEach(item => {
            const html = `
                <div class="cart-item" data-id="${item.id}">
                    <div class="item-image">
                        <img src="${item.image}" alt="${item.title}">
                    </div>
                    <div class="item-details">
                        <h3>${item.title}</h3>
                        <p class="item-instructor">${item.instructor}</p>
                        <div class="item-meta">
                            ${item.meta} 
                            ${item.rating ? `<span>${item.rating}</span>` : ''}
                        </div>
                    </div>
                    <div class="item-price">
                        <span class="original-price">${item.originalPrice}</span>
                        <span class="current-price">${item.price}</span>
                    </div>
                    <div class="item-actions">
                        <button class="remove-btn" onclick="CartManager.removeFromCart('${item.id}')">🗑️</button>
                    </div>
                </div>
            `;
            container.insertAdjacentHTML('beforeend', html);
        });

        CartManager.updateSummary();
    },

    updateSummary: () => {
        const cart = CartManager.getCart();
        let subtotal = 0;
        let discount = 0; // We could calculate this if we parsed original price
        let tax = 0;

        cart.forEach(item => {
            const price = parseFloat(item.price.replace(/[^\d.]/g, ''));
            const original = parseFloat(item.originalPrice.replace(/[^\d.]/g, ''));
            if (!isNaN(price)) subtotal += price;
            if (!isNaN(original) && !isNaN(price)) discount += (original - price);
        });

        const formatter = new Intl.NumberFormat('en-IN', {
            style: 'currency',
            currency: 'INR',
            minimumFractionDigits: 2
        });

        const subtotalEl = document.getElementById('subtotal-value');
        const subtotalLabel = document.getElementById('subtotal-label');
        const totalEl = document.getElementById('total-value');
        const discountEl = document.querySelector('.summary-row .discount');

        if (subtotalLabel) subtotalLabel.textContent = `Subtotal (${cart.length} items)`;
        if (subtotalEl) subtotalEl.textContent = formatter.format(subtotal);
        if (totalEl) totalEl.textContent = formatter.format(subtotal); // Assuming tax is 0 for now or included
        // Ensure discount is shown as negative
        if (discountEl) discountEl.textContent = `-${formatter.format(discount)}`;

        // Hide/Show summary based on emptiness? Maybe keep it but zero out.
    },

    updateButtons: () => {
        const isLoggedIn = localStorage.getItem('isLoggedIn') === 'true';
        const purchasedCourses = JSON.parse(localStorage.getItem('purchasedCourses') || '[]');
        const cart = CartManager.getCart();
        const cartIds = cart.map(i => i.id);

        const cards = document.querySelectorAll('[data-id]');

        cards.forEach(card => {
            const courseId = card.getAttribute('data-id');
            const btn = card.querySelector('a.btn, a.action-btn');

            if (btn) {
                // Clear previous event listeners by cloning
                const newBtn = btn.cloneNode(true);
                btn.parentNode.replaceChild(newBtn, btn);

                if (!isLoggedIn) {
                    newBtn.textContent = 'Enroll Now';
                    newBtn.href = 'signin.html';

                    // Set redirect so user comes back here after login
                    newBtn.addEventListener('click', (e) => {
                        // We don't prevent default, we just set the storage before navigation happens
                        localStorage.setItem('redirectAfterLogin', window.location.href);
                    });

                    newBtn.classList.remove('btn-success', 'btn-warning');
                    newBtn.classList.add('btn-primary');
                } else if (purchasedCourses.includes(courseId)) {
                    newBtn.textContent = 'Start Learning';
                    newBtn.href = 'dashboard.html';
                    newBtn.className = 'btn btn-outline btn-sm action-btn';
                    newBtn.style.backgroundColor = '#10b981';
                    newBtn.style.color = 'white';
                    newBtn.style.borderColor = '#10b981';
                } else if (cartIds.includes(courseId)) {
                    newBtn.textContent = 'Go to Cart';
                    newBtn.href = 'cart.html';
                    newBtn.className = 'btn btn-outline btn-sm action-btn';
                    newBtn.style.backgroundColor = '';
                    newBtn.style.color = '';
                    newBtn.style.borderColor = '';
                } else {
                    newBtn.textContent = 'Add to Cart';
                    newBtn.href = '#';
                    newBtn.className = 'btn btn-outline btn-sm action-btn';
                    newBtn.style.backgroundColor = '';
                    newBtn.style.color = '';
                    newBtn.style.borderColor = '';

                    newBtn.addEventListener('click', (e) => {
                        e.preventDefault();
                        CartManager.addToCart(courseId);
                    });
                }
            }
        });
    },

    renderCheckout: () => {
        const container = document.getElementById('checkout-items-container');
        if (!container) return;

        const cart = CartManager.getCart();

        let subtotal = 0;
        container.innerHTML = '';

        if (cart.length === 0) {
            container.innerHTML = '<p style="text-align: center; color: #6b7280; padding: 20px;">Your cart is empty.</p>';
            // Optionally redirect: window.location.href = 'internship.html';
        }

        cart.forEach(item => {
            // Price calculation
            const price = parseFloat(item.price.replace(/[^\d.]/g, ''));
            if (!isNaN(price)) subtotal += price;

            const html = `
                <div class="mini-cart-item" style="display: flex; gap: 16px; margin-bottom: 20px; align-items: center;">
                    <div class="mini-img-wrapper" style="width: 60px; height: 60px; border-radius: 8px; overflow: hidden; position: relative;">
                        <img src="${item.image}" alt="${item.title}" style="width: 100%; height: 100%; object-fit: cover;">
                        <span class="mini-qty" style="position: absolute; top: -5px; right: -5px; background: #6b7280; color: white; border-radius: 50%; width: 18px; height: 18px; font-size: 10px; display: flex; align-items: center; justify-content: center;">1</span>
                    </div>
                    <div class="mini-details" style="flex: 1;">
                        <h4 style="font-size: 0.9rem; margin-bottom: 4px; line-height: 1.3;">${item.title}</h4>
                        <div class="mini-prices" style="font-size: 0.85rem;">
                             <span class="mini-original" style="text-decoration: line-through; color: #9ca3af; margin-right: 8px;">${item.originalPrice}</span>
                            <span class="mini-current" style="font-weight: 600; color: #111827;">${item.price}</span>
                        </div>
                    </div>
                </div>
            `;
            container.insertAdjacentHTML('beforeend', html);
        });

        const formatter = new Intl.NumberFormat('en-IN', {
            style: 'currency',
            currency: 'INR',
            minimumFractionDigits: 2
        });

        // Update totals
        const subtotalEl = document.getElementById('checkout-subtotal');
        const totalEl = document.getElementById('checkout-total');

        if (subtotalEl) subtotalEl.textContent = formatter.format(subtotal);
        if (totalEl) totalEl.textContent = formatter.format(subtotal);
    }
};

document.addEventListener('DOMContentLoaded', () => {
    // Check for cart container or course cards
    if (document.getElementById('cart-items-container')) {
        CartManager.renderCart();
    }

    // Check for checkout container
    if (document.getElementById('checkout-items-container')) {
        CartManager.renderCheckout();
    }

    // Always try to update buttons if they exist
    CartManager.updateButtons();

    // Handle Place Order
    const placeOrderBtn = document.querySelector('.place-order-btn');
    if (placeOrderBtn) {
        // Pre-fill inputs if available in localStorage
        const storedName = localStorage.getItem('user_name');
        const storedEmail = localStorage.getItem('user_email');
        if (storedName) {
            document.getElementById('checkout-name').value = storedName;
            const billingName = document.querySelector('.billing-name');
            if (billingName) billingName.textContent = storedName;
        }
        if (storedEmail) document.getElementById('checkout-email').value = storedEmail;

        placeOrderBtn.addEventListener('click', function (e) {
            e.preventDefault();

            // Get Input Values
            const name = document.getElementById('checkout-name').value;
            const email = document.getElementById('checkout-email').value;
            const phone = document.getElementById('checkout-phone').value;
            const totalElement = document.getElementById('checkout-total');

            // Basic Validation
            if (!name || !email || !phone) {
                alert("Please fill in all contact details (Name, Email, Phone).");
                return;
            }

            // Parse Total Amount (Remove ₹ and commas)
            let totalAmount = 9900; // Default fallback
            if (totalElement) {
                const totalText = totalElement.textContent.replace(/[^\d.]/g, ''); // "99.00"
                totalAmount = parseFloat(totalText) * 100; // Convert to paise (9900)
            }

            const originalText = this.textContent;
            this.textContent = 'Processing...';
            this.disabled = true;
            this.style.opacity = '0.7';

            // Razorpay Options
            const options = {
                "key": "rzp_test_YOUR_KEY_HERE", // Replace with your actual key
                "amount": totalAmount.toString(),
                "currency": "INR",
                "name": "OurFirstCode",
                "description": "Internship Program Enrollment",
                "image": "favicon_white-removebg-preview.png",
                "handler": function (response) {
                    // Payment Success - Save to Database
                    const cart = CartManager.getCart();
                    const purchased = JSON.parse(localStorage.getItem('purchasedCourses') || '[]');

                    // Use Promise.all to save all cart items to DB
                    Promise.all(cart.map(item => {
                        return fetch('save-enrollment.php', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                course_id: item.id,
                                course_name: item.title,
                                payment_id: response.razorpay_payment_id,
                                amount: parseFloat(item.price.replace(/[^\d.]/g, ''))
                            })
                        });
                    })).then(results => {
                        // Success: Clear cart & redirect
                        cart.forEach(item => {
                            if (!purchased.includes(item.id)) purchased.push(item.id);
                        });
                        localStorage.setItem('purchasedCourses', JSON.stringify(purchased));
                        localStorage.setItem('cart', '[]'); // Clear cart
                        window.location.href = 'order-success.html';
                    }).catch(err => {
                        // Error saving to DB, but payment was successful
                        console.error('Backend sync error:', err);
                        window.location.href = 'order-success.html?error=sync-failure';
                    });
                },
                "prefill": {
                    "name": name,
                    "email": email,
                    "contact": phone
                },
                "theme": {
                    "color": "#2563eb"
                },
                "modal": {
                    "ondismiss": function () {
                        // Handle modal closure by user
                        const btn = document.querySelector('.place-order-btn');
                        if (btn) {
                            btn.textContent = originalText;
                            btn.disabled = false;
                            btn.style.opacity = '1';
                        }
                    }
                }
            };

            const rzp1 = new Razorpay(options);

            // Handle Payment Failure
            rzp1.on('payment.failed', function (response) {
                alert("Payment Failed: " + response.error.description);
                const btn = document.querySelector('.place-order-btn');
                if (btn) {
                    btn.textContent = originalText;
                    btn.disabled = false;
                    btn.style.opacity = '1';
                }
            });

            rzp1.open();
        });
    }
});

// Button updates are now handled by CartManager.updateButtons() calling automatically
// We remove the old updateCourseButtons function and its init listener to avoid duplicates/conflicts

// Fix for BFCache: Ensure cart button state is refreshed when navigating back
window.addEventListener('pageshow', (event) => {
    CartManager.updateButtons();
    if (document.getElementById('cart-items-container')) {
        CartManager.renderCart();
    }
});

// --- Split Dropdown Logic ---
window.toggleSplitDropdown = function (btn) {
    const parent = btn.closest('.split-dropdown');
    const popover = parent.querySelector('.custom-dropdown-popover');

    // Close other dropdowns
    document.querySelectorAll('.custom-dropdown-popover.show').forEach(p => {
        if (p !== popover) {
            p.classList.remove('show');
            const pToggle = p.parentElement.querySelector('.arrow-toggle');
            if (pToggle) pToggle.classList.remove('active');
        }
    });

    // Toggle current
    popover.classList.toggle('show');
    btn.classList.toggle('active');
};

// Close when clicking outside
document.addEventListener('click', (e) => {
    if (!e.target.closest('.split-dropdown')) {
        document.querySelectorAll('.custom-dropdown-popover.show').forEach(p => {
            p.classList.remove('show');
            const pToggle = p.parentElement.querySelector('.arrow-toggle');
            if (pToggle) pToggle.classList.remove('active');
        });
    }
});

window.toggleDashboardMobileMenu = function() {
    // Try both generic header and specific dashboard-header
    const header = document.querySelector('.dashboard-header') || document.querySelector('header');
    if (header) {
        header.classList.toggle('nav-open');
        
        // Prevent body scroll when menu is open
        if (header.classList.contains('nav-open')) {
            document.body.style.overflow = 'hidden';
        } else {
            document.body.style.overflow = '';
        }
    }
};

// --- Internship Sorting Logic ---
window.handleSidebarFilter = function() {
    const searchInput = document.querySelector('.search-input');
    const query = searchInput ? searchInput.value : '';
    
    // Save state
    const activeFilters = Array.from(document.querySelectorAll('.filter-checkbox input:checked'))
                               .map(cb => cb.parentElement.innerText.trim());
    sessionStorage.setItem('internship_active_filters', JSON.stringify(activeFilters));
    sessionStorage.setItem('internship_search_query', query);
    sessionStorage.setItem('internship_current_page', '1'); // Reset to page 1 on filter change
    
    window.filterInternships(query);
};

window.clearAllFilters = function() {
    // Clear search
    const searchInput = document.querySelector('.search-input');
    if (searchInput) searchInput.value = '';
    
    // Clear checkboxes
    document.querySelectorAll('.filter-checkbox input').forEach(input => input.checked = false);
    
    // Reset sort
    const sortSelect = document.querySelector('.filter-select');
    if (sortSelect) sortSelect.value = '';

    // Clear session storage
    sessionStorage.removeItem('internship_active_filters');
    sessionStorage.removeItem('internship_search_query');
    sessionStorage.removeItem('internship_current_page');

    window.filterInternships('');
};

window.handleInternshipSort = function(criteria) {
    const container = document.querySelector('.internships-grid-page') || document.querySelector('.internships-grid');
    if (!container) return;

    const cards = Array.from(container.querySelectorAll('.internship-card'));
    
    cards.sort((a, b) => {
        if (criteria === 'popular') {
            const countA = parseInt(a.querySelector('.card-meta span').innerText.replace(/\D/g, '')) || 0;
            const countB = parseInt(b.querySelector('.card-meta span').innerText.replace(/\D/g, '')) || 0;
            return countB - countA; // Descending
        } else if (criteria === 'rating') {
            const rateA = parseFloat(a.querySelector('.rating-text').innerText.split(' ')[0]) || 0;
            const rateB = parseFloat(b.querySelector('.rating-text').innerText.split(' ')[0]) || 0;
            return rateB - rateA; // Descending
        } else if (criteria === 'oldest') {
            // Simply reverse the DOM order for this demo
            return 1; 
        } else {
            // Newest/Default: we'd need a date but for now we'll just keep original array order if possible
            // Or just return 0 to maintain current logic
            return 0;
        }
    });

    // Re-append in new order
    cards.forEach(card => container.appendChild(card));

    // Refresh current search and pagination to reflect new order
    const searchInput = document.querySelector('.search-input');
    if (searchInput) {
        window.filterInternships(searchInput.value);
    } else {
        window.filterInternships('');
    }
};

// --- Internship Search Logic & Pagination ---
let currentPage = 1;
const itemsPerPage = 6;

window.filterInternships = function(query) {
    const searchTerm = query.toLowerCase().trim();
    const cards = document.querySelectorAll('.internship-grid .internship-card, .internships-grid .internship-card, .internships-grid-page .internship-card');
    const container = document.querySelector('.internship-grid') || document.querySelector('.internships-grid') || document.querySelector('.internships-grid-page');
    const paginationContainer = document.getElementById('internship-pagination');
    
    // Get Active Sidebar Filters
    const activeFilters = Array.from(document.querySelectorAll('.filter-checkbox input:checked'))
                               .map(cb => (cb.value || cb.parentElement.innerText.trim()).toLowerCase());

    let visibleCards = [];

    cards.forEach(card => {
        const title = card.querySelector('h3').innerText.toLowerCase();
        const instructor = card.querySelector('.instructor').innerText.toLowerCase();
        const fullText = title + ' ' + instructor;

        // Check Search Match
        const matchesSearch = fullText.includes(searchTerm);
        
        // Check Sidebar Filter Match
        const cardDuration = card.getAttribute('data-duration') || '';
        const cardCategory = card.getAttribute('data-category') || '';
        const cardFullText = fullText + ' ' + cardDuration + ' ' + cardCategory;

        let matchesSidebar = activeFilters.length === 0;
        if (!matchesSidebar) {
            matchesSidebar = activeFilters.some(filter => cardFullText.includes(filter));
        }

        if (matchesSearch && matchesSidebar) {
            visibleCards.push(card);
        } else {
            card.style.display = 'none';
        }
    });

    // Handle No Results State
    let noResultsMsg = document.getElementById('no-results-message');
    const resultsText = document.getElementById('results-count-text');
    
    if (resultsText) {
        if (searchTerm === '') {
            resultsText.innerText = '';
        } else {
            resultsText.innerText = `Showing ${visibleCards.length} matches`;
        }
    }

    if (visibleCards.length === 0) {
        if (paginationContainer) paginationContainer.style.display = 'none';
        if (!noResultsMsg) {
            noResultsMsg = document.createElement('div');
            noResultsMsg.id = 'no-results-message';
            noResultsMsg.style.cssText = 'grid-column: 1/-1; text-align: center; padding: 60px 20px; background: #f8fafc; border-radius: 12px; border: 1px dashed #cbd5e1;';
            noResultsMsg.innerHTML = `
                <i class="ri-search-line" style="font-size: 3rem; color: #94a3b8; display: block; margin-bottom: 15px;"></i>
                <h3 style="color: #1e293b; margin-bottom: 8px;">No internships found</h3>
                <p style="color: #64748b;">Try adjusting your search term (e.g., "Python", "MERN", "1-month").</p>
            `;
            container.appendChild(noResultsMsg);
        }
    } else {
        if (noResultsMsg) noResultsMsg.remove();
        
        // If searching, we usually disable pagination or show all results
        // But the user wants "6 in one page", so we will paginate the SEARCH RESULTS too!
        renderPagination(visibleCards.length, visibleCards);
        showPage(1, visibleCards);
    }
};

function renderPagination(totalItems, itemsToPaginate) {
    const paginationContainer = document.getElementById('internship-pagination');
    if (!paginationContainer) return;

    const pageCount = Math.ceil(totalItems / itemsPerPage);
    if (pageCount <= 1) {
        paginationContainer.style.display = 'none';
        return;
    }

    paginationContainer.style.display = 'flex';
    let html = '';
    
    // Prev Button
    html += `<button class="pagination-btn pagination-arrow ${currentPage === 1 ? 'disabled' : ''}" onclick="changePage(${currentPage - 1})"><i class="ri-arrow-left-s-line"></i> Prev</button>`;

    for (let i = 1; i <= pageCount; i++) {
        html += `<button class="pagination-btn ${i === currentPage ? 'active' : ''}" onclick="changePage(${i})">${i}</button>`;
    }

    // Next Button
    html += `<button class="pagination-btn pagination-arrow ${currentPage === pageCount ? 'disabled' : ''}" onclick="changePage(${currentPage + 1})">Next <i class="ri-arrow-right-s-line"></i></button>`;

    paginationContainer.innerHTML = html;

    window.changePage = function(page) {
        currentPage = page;
        sessionStorage.setItem('internship_current_page', page.toString());
        showPage(page, itemsToPaginate);
        renderPagination(totalItems, itemsToPaginate);
        // Scroll to top of grid
        const container = document.querySelector('.internships-filters');
        if (container) container.scrollIntoView({ behavior: 'smooth' });
    };
}

function showPage(page, items) {
    const start = (page - 1) * itemsPerPage;
    const end = start + itemsPerPage;

    // First hide all cards in the grid
    const allCards = document.querySelectorAll('.internship-card');
    allCards.forEach(c => c.style.display = 'none');

    // Show only the segmented items
    items.forEach((card, index) => {
        if (index >= start && index < end) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// Initial Call - Load State from SessionStorage
document.addEventListener('DOMContentLoaded', () => {
    if (window.location.pathname.includes('internship.html')) {
        const searchInput = document.querySelector('.search-input');
        
        // 1. Restore Search Query
        const savedQuery = sessionStorage.getItem('internship_search_query') || '';
        if (searchInput) searchInput.value = savedQuery;

        // 2. Restore Filters
        const savedFilters = JSON.parse(sessionStorage.getItem('internship_active_filters') || '[]');
        if (savedFilters.length > 0) {
            document.querySelectorAll('.filter-checkbox').forEach(label => {
                const text = label.innerText.trim();
                if (savedFilters.includes(text)) {
                    label.querySelector('input').checked = true;
                }
            });
        }

        // 3. Restore Page
        const savedPage = parseInt(sessionStorage.getItem('internship_current_page') || '1');
        currentPage = savedPage;

        // Apply filters (which will trigger pagination render and showPage)
        window.filterInternships(savedQuery);
        
        // Ensure the correct page is shown if we were on page > 1
        // (filterInternships(savedQuery) calls renderPagination + showPage(1, ...), so we override)
        if (savedPage > 1) {
            // We need to re-find the items to paginate after filterInternships has run its logic
            setTimeout(() => {
                const visibleCards = Array.from(document.querySelectorAll('.internship-card')).filter(c => c.dataset.filtered !== 'false');
                // The filterInternships logic already filters visible cards. 
                // Let's just call changePage directly if possible or re-run showPage
                window.changePage(savedPage);
            }, 0);
        }
    }
});


// Local Link Resolver for OurFirstCode Subdomains
(function() {
    var hostname = window.location.hostname;
    var isLocal = hostname === 'localhost' || hostname === '127.0.0.1' || window.location.protocol === 'file:' || hostname.indexOf('192.168.') === 0 || hostname.indexOf('10.') === 0 || hostname.indexOf('.vercel.app') !== -1;
    
    if (isLocal) {
        function resolveLinks() {
            var path = window.location.pathname.toLowerCase();
            var currentFolder = '';
            if (path.indexOf('/ourfirstcode_main files/') !== -1 || path.indexOf('/ourfirstcode_main%20files/') !== -1) {
                currentFolder = 'main';
            } else if (path.indexOf('/careers/') !== -1) {
                currentFolder = 'careers';
            } else if (path.indexOf('/internships/') !== -1) {
                currentFolder = 'internships';
            } else if (path.indexOf('/blog/') !== -1) {
                currentFolder = 'blog';
            }

            var links = document.querySelectorAll('a[href]');
            links.forEach(function(link) {
                var href = link.getAttribute('href');
                if (!href) return;
                
                var targetDomain = '';
                var targetPath = '';
                
                if (href.indexOf('https://careers.ourfirstcode.com') === 0) {
                    targetDomain = 'careers';
                    targetPath = href.substring('https://careers.ourfirstcode.com'.length);
                } else if (href.indexOf('https://internships.ourfirstcode.com') === 0) {
                    targetDomain = 'internships';
                    targetPath = href.substring('https://internships.ourfirstcode.com'.length);
                } else if (href.indexOf('https://ourfirstcode.com') === 0) {
                    targetDomain = 'main';
                    targetPath = href.substring('https://ourfirstcode.com'.length);
                } else if (href.indexOf('https://blog.ourfirstcode.com') === 0) {
                    targetDomain = 'blog';
                    targetPath = href.substring('https://blog.ourfirstcode.com'.length);
                } else {
                    return;
                }
                
                if (targetPath && targetPath.indexOf('/') !== 0) {
                    targetPath = '/' + targetPath;
                }
                if (targetPath === '/' || targetPath === '') {
                    targetPath = '/index.html';
                }
                
                var prefix = '';
                if (currentFolder === 'main') {
                    if (targetDomain === 'main') prefix = '.';
                    else if (targetDomain === 'careers') prefix = '../careers';
                    else if (targetDomain === 'internships') prefix = '../internships';
                    else if (targetDomain === 'blog') prefix = '../blog';
                } else if (currentFolder === 'careers') {
                    if (targetDomain === 'main') prefix = '../OurFirstCode_main files';
                    else if (targetDomain === 'careers') prefix = '.';
                    else if (targetDomain === 'internships') prefix = '../internships';
                    else if (targetDomain === 'blog') prefix = '../blog';
                } else if (currentFolder === 'internships') {
                    if (targetDomain === 'main') prefix = '../OurFirstCode_main files';
                    else if (targetDomain === 'careers') prefix = '../careers';
                    else if (targetDomain === 'internships') prefix = '.';
                    else if (targetDomain === 'blog') prefix = '../blog';
                } else if (currentFolder === 'blog') {
                    if (targetDomain === 'main') prefix = '../OurFirstCode_main files';
                    else if (targetDomain === 'careers') prefix = '../careers';
                    else if (targetDomain === 'internships') prefix = '../internships';
                    else if (targetDomain === 'blog') prefix = '.';
                } else {
                    if (targetDomain === 'main') { link.setAttribute('href', '/OurFirstCode_main files' + targetPath); return; }
                    if (targetDomain === 'careers') { link.setAttribute('href', '/careers' + targetPath); return; }
                    if (targetDomain === 'internships') { link.setAttribute('href', '/internships' + targetPath); return; }
                    if (targetDomain === 'blog') { link.setAttribute('href', '/blog' + targetPath); return; }
                }
                
                link.setAttribute('href', prefix + targetPath);
            });
        }
        
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', resolveLinks);
        } else {
            resolveLinks();
        }
    }
})();


