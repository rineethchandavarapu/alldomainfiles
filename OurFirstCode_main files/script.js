// Navigation functionality - Clean and optimized
document.addEventListener('DOMContentLoaded', function () {
    'use strict';

    // --- Experiment: Pure Arrow Preloader ---
    const preloader = document.getElementById('ofc-preloader');
    if (preloader) {
        setTimeout(() => {
            preloader.classList.add('preloader-hidden');
            setTimeout(() => { if (preloader.parentNode) preloader.remove(); }, 600);
        }, 800);
    }

    console.log('DOM loaded - initializing navbar highlighting...');

    // Get navigation links
    const navLinks = document.querySelectorAll('.nav-link[href^="#"]');
    console.log('Found nav links:', navLinks.length);

    // Clean navbar highlighting function - Edge compatible
    function updateNavbarHighlighting() {
        if (window.isManualScrolling) return;
        const scrollPos = window.pageYOffset || document.documentElement.scrollTop || document.body.scrollTop || 0;
        const homeLink = document.querySelector('.nav-link[href="#home"]');
        const allNavLinks = document.querySelectorAll('.nav-link');

        // Remove active from all links first - Edge compatible
        for (let i = 0; i < allNavLinks.length; i++) {
            const link = allNavLinks[i];
            link.classList.remove('active');
            // Clear any forced styles - Edge compatible
            link.style.color = '';
            link.style.background = '';
            link.style.backgroundColor = '';
            link.style.border = '';
            link.style.borderRadius = '';
            link.style.boxShadow = '';
            link.style.textShadow = '';
            link.style.transform = '';
            link.style.webkitTransform = '';
            link.style.msTransform = '';
        }

        if (scrollPos < 400) {
            // At home section - make Home button glow automatically
            if (homeLink) {
                homeLink.classList.add('active');
                console.log('✅ HOME AUTO-GLOWING');
                homeLink.style.color = '#4a90e2';
                homeLink.style.backgroundColor = 'transparent';
            }
        } else {
            // Check if we're at the very bottom of the page
            const atBottom = (window.innerHeight + scrollPos) >= document.documentElement.scrollHeight - 60;

            if (atBottom) {
                const contactLink = document.querySelector('.nav-link[href="#contact"]');
                if (contactLink) {
                    contactLink.classList.add('active');
                    console.log('✅ CONTACT AUTO-GLOWING (at bottom)');
                    return;
                }
            }

            // Bottom-to-top ordered sections for priority detection
            const sections = [
                { id: 'contact', element: document.getElementById('contact') },
                { id: 'internship', element: document.getElementById('internship') },
                { id: 'faq', element: document.getElementById('faq') },
                { id: 'technologies', element: document.getElementById('technologies') },
                { id: 'portfolio', element: document.getElementById('portfolio') },
                { id: 'pricing', element: document.getElementById('pricing') },
                { id: 'services', element: document.getElementById('services') },
                { id: 'why-choose', element: document.getElementById('why-choose') },
                { id: 'about', element: document.getElementById('about') }
            ];

            // Map: section ID → anchor href to highlight.
            // Sections that have no #anchor nav link use a special 'external:' prefix.
            const sectionMap = {
                'technologies': 'portfolio', // tech section → highlight Projects
                'pricing': 'services',  // pricing → highlight Services
                'why-choose': 'about',     // why-choose → highlight About Us
                // 'faq' has no navbar link — leave it unmapped so nothing highlights
                'internship': 'external:internships.ourfirstcode.com' // internship banner → external link
            };

            const navbarHeight = document.querySelector('.navbar').offsetHeight || 70;

            for (let i = 0; i < sections.length; i++) {
                const section = sections[i];
                if (section.element && scrollPos >= section.element.offsetTop - navbarHeight - 10) {
                    let mappedValue = sectionMap[section.id] || section.id;
                    let sectionLink;

                    if (mappedValue.startsWith('external:')) {
                        // Find nav link by partial external URL match
                        const keyword = mappedValue.replace('external:', '');
                        sectionLink = document.querySelector('.nav-link[href*="' + keyword + '"]');
                    } else {
                        sectionLink = document.querySelector('.nav-link[href="#' + mappedValue + '"]');
                    }

                    if (sectionLink) {
                        sectionLink.classList.add('active');
                        console.log('✅ ' + mappedValue.toUpperCase() + ' AUTO-GLOWING');
                    }
                    break;
                }
            }
        }
    }

    // Smooth scrolling for navigation links
    navLinks.forEach(link => {
        link.addEventListener('click', function (e) {
            e.preventDefault();

            const targetId = this.getAttribute('href').substring(1);

            // Special handling for Home button - always scroll to top
            if (targetId === 'home') {
                // Close mobile menu if open
                const navbarCollapse = document.querySelector('.navbar-collapse');
                if (navbarCollapse && navbarCollapse.classList.contains('show')) {
                    const bsCollapse = new bootstrap.Collapse(navbarCollapse, {
                        toggle: false
                    });
                    bsCollapse.hide();
                }

                // Always scroll to the very top for Home
                window.scrollTo({
                    top: 0,
                    behavior: 'smooth'
                });
                return;
            }

            // Handle other navigation links
            const targetElement = document.getElementById(targetId);

            if (targetElement) {
                // Close mobile menu if open
                const navbarCollapse = document.querySelector('.navbar-collapse');
                if (navbarCollapse && navbarCollapse.classList.contains('show')) {
                    const bsCollapse = new bootstrap.Collapse(navbarCollapse, { toggle: false });
                    bsCollapse.hide();
                }

                // Close custom popovers if any
                if (typeof closeAllDropdowns === 'function') {
                    closeAllDropdowns();
                } else {
                    document.querySelectorAll('.custom-dropdown-popover.show').forEach(p => {
                        p.classList.remove('show');
                        const pToggle = p.parentElement.querySelector('.arrow-toggle');
                        if (pToggle) pToggle.classList.remove('active');
                    });
                    const backdrop = document.querySelector('.nav-backdrop');
                    if (backdrop) backdrop.classList.remove('show');
                }

                // Force manual override to fix highlighting immediately
                window.isManualScrolling = true;
                document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
                this.classList.add('active');

                // Scroll to target with offset
                const offset = 70;
                const elementPosition = targetElement.offsetTop;
                const offsetPosition = elementPosition - offset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });

                // Clear manual override after animation
                setTimeout(() => { window.isManualScrolling = false; }, 1000);
            }
        });
    });

    // Navbar background change on scroll
    const navbar = document.querySelector('.navbar');
    const aboutSection = document.getElementById('about');

    function changeNavbarBackground() {
        if (aboutSection && navbar) {
            const aboutSectionTop = aboutSection.offsetTop - 70;
            const scrollPosition = window.pageYOffset || document.documentElement.scrollTop || document.body.scrollTop || 0;

            if (scrollPosition >= aboutSectionTop) {
                navbar.style.backgroundImage = 'none';
                navbar.style.backgroundColor = '#000000';
                navbar.style.backdropFilter = 'none';
                navbar.style.webkitBackdropFilter = 'none'; // Edge compatibility
            } else {
                navbar.style.backgroundImage = 'none';
                navbar.style.backgroundColor = '#000000';
                navbar.style.backdropFilter = 'none';
                navbar.style.webkitBackdropFilter = 'none'; // Edge compatibility
            }
        }
    }

    // Add scroll listeners - Clean and fast with Edge compatibility
    if (window.addEventListener) {
        window.addEventListener('scroll', function () {
            changeNavbarBackground();
            updateNavbarHighlighting();
        }, { passive: true });
    } else if (window.attachEvent) {
        // IE/Edge fallback
        window.attachEvent('onscroll', function () {
            changeNavbarBackground();
            updateNavbarHighlighting();
        });
    }

    // Initial setup
    console.log('🚀 Setting up initial navbar highlighting...');
    changeNavbarBackground();
    updateNavbarHighlighting();

    // Run after page loads to ensure Home glows initially
    setTimeout(() => {
        updateNavbarHighlighting();
        console.log('🏠 Initial navbar highlighting complete');
    }, 500);

    // Edge compatibility - Force brand subtitle text
    setTimeout(function () {
        const brandSubtitle = document.querySelector('.brand-subtitle');
        if (brandSubtitle) {
            // Force the text content for Edge
            brandSubtitle.textContent = 'Innovate. Achieve.';
            brandSubtitle.innerHTML = 'Innovate. Achieve.';

            // Force styles for Edge
            brandSubtitle.style.textTransform = 'none';
            brandSubtitle.style.fontVariant = 'normal';

            console.log('🔧 Edge compatibility: Brand subtitle forced to "Innovate. Achieve."');
        }
    }, 100);

    // Button click handlers with mobile support
    const contactBtn = document.querySelector('.btn-contact');
    const internshipBtn = document.querySelector('.btn-internship');

    function scrollToContact(isQuote = false) {
        console.log('Scrolling to contact. Quote mode:', isQuote);
        const contactSection = document.getElementById('contact');
        if (contactSection) {
            // Close mobile menu if open
            const navbarCollapse = document.querySelector('.navbar-collapse');
            if (navbarCollapse && navbarCollapse.classList.contains('show')) {
                const bsCollapse = new bootstrap.Collapse(navbarCollapse, {
                    toggle: false
                });
                bsCollapse.hide();
            }

            // Scroll to contact section
            const offset = window.innerWidth <= 768 ? 80 : 70;
            const elementPosition = contactSection.offsetTop;
            const offsetPosition = elementPosition - offset;

            window.scrollTo({
                top: offsetPosition,
                behavior: 'smooth'
            });

            // If it's a quote request, auto-fill and focus
            if (isQuote) {
                const subjectField = document.getElementById('subject');
                const nameField = document.getElementById('name');

                if (subjectField) {
                    subjectField.value = "Quote Request: New Project Inquiry";
                }

                // Focus name field after scroll finishes
                setTimeout(() => {
                    if (nameField) nameField.focus();
                }, 800);
            }
        }
    }

    function scrollToInternship() {
        console.log('🚀 Careers button clicked - redirecting to careers page');
        console.log('Current location:', window.location.href);

        // Add a small delay to ensure any animations complete
        setTimeout(() => {
            window.location.href = 'https://careers.ourfirstcode.com';
        }, 100);
    }

    // Check if we're on careers page
    const isCareersPage = document.body.classList.contains('careers-page') ||
        document.querySelector('.careers-navbar') !== null ||
        window.location.pathname.includes('careers');
    const contactBtnHero = document.getElementById('contactBtnHero');
    if (contactBtnHero) {
        contactBtnHero.addEventListener('click', function (e) {
            e.preventDefault();
            scrollToContact(false);
        });
        contactBtnHero.addEventListener('touchstart', function (e) {
            e.preventDefault();
            scrollToContact(false);
        }, { passive: false });
    }

    if (contactBtn && !contactBtnHero) {
        // Regular contact buttons (non-quote)
        contactBtn.addEventListener('click', function () { scrollToContact(false); });
        contactBtn.addEventListener('touchstart', function (e) {
            e.preventDefault();
            scrollToContact(false);
        }, { passive: false });
    }

    if (internshipBtn && !isCareersPage) {
        // Only add redirect behavior on main page, not careers page
        console.log('Setting up careers button click handler');

        // Handle both button and link clicks
        internshipBtn.addEventListener('click', function (e) {
            e.preventDefault(); // Prevent default link behavior
            scrollToInternship();
        });

        internshipBtn.addEventListener('touchstart', function (e) {
            e.preventDefault();
            scrollToInternship();
        }, { passive: false });

        console.log('Careers button handler attached');
    }

    // Add scroll effect to navbar
    window.addEventListener('scroll', function () {
        const navbar = document.querySelector('.navbar');
        if (navbar) {
            if (window.scrollY > 100) {
                navbar.style.boxShadow = '0 2px 10px rgba(0,0,0,0.1)';
            } else {
                navbar.style.boxShadow = 'none';
            }
        }
    });

    // Add animation on page load
    const heroContent = document.querySelector('.hero-content');
    if (heroContent) {
        heroContent.style.opacity = '0';
        heroContent.style.transform = 'translateY(30px)';

        setTimeout(() => {
            heroContent.style.transition = 'all 0.8s ease';
            heroContent.style.opacity = '1';
            heroContent.style.transform = 'translateY(0)';
        }, 200);
    }

    // UNIFIED SMART ACCORDION SYSTEM
    setTimeout(function () {
        const accordionHeaders = document.querySelectorAll('.accordion-header');

        accordionHeaders.forEach(function (header) {
            header.onclick = function () {
                const currentItem = this.parentElement;
                const container = this.closest('.accordion-list');
                const wasOpen = currentItem.classList.contains('opened-box');

                if (container) {
                    // Scope closure to the current container only (Independent sections)
                    container.querySelectorAll('.accordion-item').forEach(function (item) {
                        item.classList.remove('opened-box');
                    });
                }

                // Toggle logic
                if (!wasOpen) {
                    currentItem.classList.add('opened-box');
                }
            };
        });
        console.log('✅ Unified Accordions Ready!');
    }, 100);

    // --- NEW: Scroll Reveal Observer ---
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                // Optional: Unobserve after revealing
                // revealObserver.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.05, // Lower threshold for faster trigger
        rootMargin: '0px' // Keep it simple for reliable triggers
    });

    const revealElements = document.querySelectorAll('.reveal');
    revealElements.forEach(el => revealObserver.observe(el));

    // --- NEW: Magnetic/Floating Hover Effects ---
    const buttons = document.querySelectorAll('.btn-contact, .btn-quote, .btn-vibrant');
    buttons.forEach(btn => {
        btn.addEventListener('mousemove', (e) => {
            const rect = btn.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;

            btn.style.transform = `translate(${x * 0.1}px, ${y * 0.1}px) translateY(-3px)`;
        });

        btn.addEventListener('mouseleave', () => {
            btn.style.transform = '';
        });
    });

    // --- SPLIT DROPDOWN LOGIC: PORTAL PATTERN ---
    // Moves popovers to document.body so they escape the navbar stacking context.
    // This ensures z-index, pointer-events, and scroll all work correctly.

    function getBackdrop() {
        let backdrop = document.querySelector('.nav-backdrop');
        if (!backdrop) {
            backdrop = document.createElement('div');
            backdrop.className = 'nav-backdrop';
            document.body.appendChild(backdrop);
            backdrop.addEventListener('click', () => closeAllDropdowns());
        }
        return backdrop;
    }

    function closeAllDropdowns() {
        // Find any open popovers (now living on body)
        document.querySelectorAll('.custom-dropdown-popover.show').forEach(p => {
            p.classList.remove('show');
            // Move back to original parent
            const originalParent = document.querySelector('[data-popover-id="' + p.dataset.portalId + '"]');
            if (originalParent) {
                originalParent.appendChild(p);
                delete p.dataset.portalId;
            }
            // Reset the arrow toggle
            const triggerId = p.dataset.triggerId;
            if (triggerId) {
                const toggle = document.getElementById(triggerId);
                if (toggle) toggle.classList.remove('active');
                delete p.dataset.triggerId;
            }
        });
        const backdrop = document.querySelector('.nav-backdrop');
        if (backdrop) backdrop.classList.remove('show');
    }

    // Give each split-dropdown a unique ID for tracking
    document.querySelectorAll('.split-dropdown').forEach((item, i) => {
        item.dataset.popoverId = 'split-dd-' + i;
    });

    window.toggleSplitDropdown = function (btn) {
        const parent = btn.closest('.split-dropdown');
        const popover = parent.querySelector('.custom-dropdown-popover');
        const isOpen = popover.classList.contains('show');

        if (isOpen) {
            closeAllDropdowns();
            return;
        }

        // Close others first
        closeAllDropdowns();

        // Give the btn a unique ID so we can reset it on close
        if (!btn.id) btn.id = 'arrow-toggle-' + Date.now();
        popover.dataset.triggerId = btn.id;
        popover.dataset.portalId = parent.dataset.popoverId;

        // Move popover to body (portal) so it escapes navbar stacking context
        document.body.appendChild(popover);

        // Position the popover at exactly 80px from top (navbar height)
        popover.style.position = 'fixed';
        popover.style.top = '80px';
        popover.style.left = '50%';
        popover.style.transform = 'translateX(-50%)';
        popover.style.zIndex = '99999';

        // Show it
        popover.classList.add('show');
        btn.classList.add('active');
        getBackdrop().classList.add('show');
    };

    // Close when clicking outside
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.split-dropdown') && !e.target.closest('.custom-dropdown-popover')) {
            closeAllDropdowns();
        }
    });

    // Handle anchor links inside dropdowns (smooth scroll)
    document.addEventListener('click', (e) => {
        const link = e.target.closest('.custom-dropdown-popover a');
        if (!link) return;

        const href = link.getAttribute('href');
        if (href && (href.startsWith('#') || href.includes('.com/#'))) {
            const targetId = href.split('#')[1];
            if (targetId) {
                const targetElement = document.getElementById(targetId);
                if (targetElement) {
                    e.preventDefault();
                    closeAllDropdowns();
                    window.isManualScrolling = true;
                    const offset = 70;
                    window.scrollTo({ top: targetElement.offsetTop - offset, behavior: 'smooth' });
                    setTimeout(() => { window.isManualScrolling = false; }, 1000);
                }
            }
        } else if (href && !href.startsWith('javascript')) {
            // Normal navigation link — close dropdown and navigate
            e.preventDefault();
            closeAllDropdowns();
            setTimeout(() => { window.location.href = href; }, 50);
        }
    });


    console.log('All scripts initialized successfully!');
});

// Scroll to Top Button Functionality
document.addEventListener('DOMContentLoaded', function () {
    const scrollToTopBtn = document.getElementById('scrollToTop');
    const aboutSection = document.getElementById('about');
    let lastScrollTop = 0;

    // Show/hide scroll to top button based on scroll position
    function toggleScrollToTopButton() {
        if (aboutSection && scrollToTopBtn) {
            const aboutSectionTop = aboutSection.offsetTop;
            const scrollPosition = window.scrollY;
            const windowHeight = window.innerHeight;
            const documentHeight = document.documentElement.scrollHeight;

            // Check if user is near the bottom of the page
            const nearBottom = scrollPosition + windowHeight >= documentHeight - 100;

            // Show button when user scrolls past About Us section but not at the very bottom
            if (scrollPosition >= aboutSectionTop - 100 && !nearBottom) {
                scrollToTopBtn.classList.add('show');
            } else {
                scrollToTopBtn.classList.remove('show');
            }

            lastScrollTop = scrollPosition;
        }
    }

    // Scroll to top when button is clicked
    if (scrollToTopBtn) {
        scrollToTopBtn.addEventListener('click', function () {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });

        // Touch support for mobile
        scrollToTopBtn.addEventListener('touchstart', function (e) {
            e.preventDefault();
            this.style.transform = 'translateY(-2px) scale(0.95)';
        }, { passive: false });

        scrollToTopBtn.addEventListener('touchend', function (e) {
            e.preventDefault();
            this.style.transform = '';

            // Trigger scroll to top
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        }, { passive: false });
    }

    // Listen for scroll events to show/hide button
    window.addEventListener('scroll', function () {
        toggleScrollToTopButton();
    });

    // Initial check
    toggleScrollToTopButton();
});

// Footer Home link scroll to top function
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Contact Form - Working Version
document.addEventListener('DOMContentLoaded', function () {
    const contactForm = document.getElementById('contactForm');
    const formMessages = document.getElementById('form-messages');
    const submitBtn = document.querySelector('#contactForm .contact-submit-btn');
    const btnText = document.querySelector('#contactForm .btn-text');
    const btnLoading = document.querySelector('#contactForm .btn-loading');

    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            e.preventDefault();
            console.log('Sending message via EmailJS...');
    
            // Show loading state
            if (btnText) btnText.style.display = 'none';
            if (btnLoading) btnLoading.style.display = 'inline-block';
            if (submitBtn) submitBtn.disabled = true;
    
            // Get form data
            const formData = new FormData(contactForm);
            const formObject = {};
            formData.forEach((value, key) => {
                formObject[key] = value;
            });
    
            // Send via EmailJS Service
            emailjs.send("service_2euy4w8", "template_ln9c4fh", formObject)
                .then(() => {
                    console.log('SUCCESS! Message sent.');
                    if (formMessages) {
                        formMessages.innerHTML = 'Message sent successfully! We will contact you soon.';
                        formMessages.className = 'form-messages success';
                        formMessages.style.display = 'block';
                    }
                    contactForm.reset();
                }, (error) => {
                    console.error('FAILED...', error);
                    if (formMessages) {
                        formMessages.innerHTML = 'Submission failed. Please try again or contact us directly.';
                        formMessages.className = 'form-messages error'; // Assuming error class exists
                        formMessages.style.display = 'block';
                    }
                })
                .finally(() => {
                    if (btnText) btnText.style.display = 'inline-block';
                    if (btnLoading) btnLoading.style.display = 'none';
                    if (submitBtn) submitBtn.disabled = false;
    
                    // Hide message after 5 seconds
                    setTimeout(() => {
                        if (formMessages) formMessages.style.display = 'none';
                    }, 5000);
                });
        });
    }
});

// Portfolio Modal Functionality
const portfolioData = [
    {
        image: 'SenseAI.png',
        title: 'SenseAI',
        author: 'OurFirstCode',
        role: 'AI Team',
        alt: 'SenseAI - AI Driven Solution'
    },
    {
        image: 'Online shopping store.png',
        title: 'Online SHOPPING',
        author: 'Gundebommu Lakkshmi Vinayack',
        role: 'COO',
        alt: 'Online Shopping Store'
    },
    {
        image: 'Education learning platforms.png',
        title: 'Online EDUCATION',
        author: 'Rineeth Chandavarapu',
        role: 'Founder',
        alt: 'Online Education Platform'
    },
    {
        image: 'creative portfolio.png',
        title: 'Creative PORTFOLIO',
        author: 'Rineeth Chandavarapu',
        role: 'Founder',
        alt: 'Creative Portfolio'
    },
    {
        image: 'summerize ai agent.png',
        title: 'MindCore AI',
        author: 'OurFirstCode',
        role: 'AI Team',
        alt: 'MindCore AI - Summarize AI Agent'
    },
    {
        image: 'Online AI Education.png',
        title: 'Online AI Education',
        author: 'OurFirstCode',
        role: 'AI Team',
        alt: 'Online AI Education'
    },
    {
        image: 'Online distribution checking app.png',
        title: 'Distribution TRACKING',
        author: 'Srujan Chirevella',
        role: 'Co-Founder',
        alt: 'Distribution Tracking App'
    },
    {
        image: 'Online Food Delivary.png',
        title: 'Food DELIVERY',
        author: 'Ananya Patel',
        role: 'Project Manager',
        alt: 'Food Delivery App'
    }
];

let currentPortfolioIndex = 0;

function openPortfolioModal(index) {
    console.log('openPortfolioModal called with index:', index);

    currentPortfolioIndex = index;
    const modal = document.getElementById('portfolioModal');

    if (!modal) {
        console.error('Portfolio modal element not found!');
        return;
    }

    console.log('Modal element found, updating content...');
    updatePortfolioModal();

    modal.style.display = 'block';
    document.body.style.overflow = 'hidden';

    console.log('Modal should now be visible');

    // Add fade-in animation
    setTimeout(() => {
        modal.style.opacity = '1';
    }, 10);
}

function closePortfolioModal() {
    const modal = document.getElementById('portfolioModal');
    modal.style.opacity = '0';

    setTimeout(() => {
        modal.style.display = 'none';
        document.body.style.overflow = 'auto';
    }, 300);
}

function navigatePortfolio(direction) {
    currentPortfolioIndex += direction;

    if (currentPortfolioIndex < 0) {
        currentPortfolioIndex = portfolioData.length - 1;
    } else if (currentPortfolioIndex >= portfolioData.length) {
        currentPortfolioIndex = 0;
    }

    updatePortfolioModal();
}

function updatePortfolioModal() {
    const data = portfolioData[currentPortfolioIndex];

    // Only update the image since we removed all other elements
    document.getElementById('modalPortfolioImage').src = data.image;
    document.getElementById('modalPortfolioImage').alt = data.alt;
}

// Function to handle image modal opening from portfolio overlay buttons
function openImageModal(imageSrc, title) {
    console.log('openImageModal called with:', imageSrc, title);

    // Find the index of the clicked portfolio item by searching portfolioData directly
    const index = portfolioData.findIndex(item => item.image === imageSrc);
    console.log('Found index:', index, 'for image:', imageSrc);

    if (index !== -1) {
        console.log('Opening portfolio modal with index:', index);
        openPortfolioModal(index);
    } else {
        console.error('Image not found in portfolio array:', imageSrc);
    }
}

// Update portfolio card click handlers - Mobile optimized
document.addEventListener('DOMContentLoaded', function () {
    const portfolioCards = document.querySelectorAll('.portfolio-card');
    let touchStartTime = 0;
    let lastTouchTime = 0;
    let touchCount = 0;

    portfolioCards.forEach((card, index) => {
        // Desktop click handler
        card.addEventListener('click', function (e) {
            // Don't open modal if clicking on overlay buttons
            if (!e.target.closest('.portfolio-overlay-btn')) {
                // Check if it's a mobile device
                if (window.innerWidth <= 768) {
                    return; // Let touch handlers handle mobile
                }
                openPortfolioModal(index);
            }
        });

        // Mobile touch handlers - ENHANCED for better mobile support
        let tapCount = 0;
        let tapTimer = null;

        card.addEventListener('touchstart', function (e) {
            touchStartTime = Date.now();
        }, { passive: true });

        card.addEventListener('touchend', function (e) {
            // Don't handle if clicking on overlay buttons
            if (e.target.closest('.portfolio-overlay-btn')) {
                return;
            }

            const touchEndTime = Date.now();
            const touchDuration = touchEndTime - touchStartTime;

            // Only handle quick taps
            if (touchDuration < 300) {
                tapCount++;

                if (tapCount === 1) {
                    // First tap - wait for potential second tap
                    tapTimer = setTimeout(() => {
                        // Single tap - show preview
                        console.log('📱 Single tap detected - showing preview');
                        showPortfolioPreview(card, index);
                        tapCount = 0;
                    }, 300);
                } else if (tapCount === 2) {
                    // Double tap - open modal
                    clearTimeout(tapTimer);
                    console.log('📱 Double tap detected - opening modal');
                    e.preventDefault(); // Prevent zoom
                    openPortfolioModal(index);
                    tapCount = 0;
                }
            }

            // Reset tap count after delay
            setTimeout(() => {
                tapCount = 0;
            }, 600);

            lastTouchTime = touchEndTime;
        }, { passive: false }); // Changed to false to allow preventDefault
    });

    // Keyboard navigation
    document.addEventListener('keydown', function (e) {
        const modal = document.getElementById('portfolioModal');
        if (modal && modal.style.display === 'block') {
            if (e.key === 'Escape') {
                closePortfolioModal();
            } else if (e.key === 'ArrowLeft') {
                navigatePortfolio(-1);
            } else if (e.key === 'ArrowRight') {
                navigatePortfolio(1);
            }
        }
    });

    // Close modal when clicking outside
    const modal = document.getElementById('portfolioModal');
    if (modal) {
        modal.addEventListener('click', function (e) {
            if (e.target === modal) {
                closePortfolioModal();
            }
        });
    }
});

// Mobile-optimized portfolio interaction
function showPortfolioPreview(card, index) {
    // Show quick preview - scale up image and show overlay for 2 seconds
    const img = card.querySelector('.portfolio-img');
    const overlay = card.querySelector('.portfolio-overlay');

    if (img && overlay) {
        // Add preview animation
        img.style.transform = 'scale(1.05)';
        overlay.style.opacity = '1';

        // Show preview text
        const previewText = document.createElement('div');
        previewText.className = 'preview-text';
        previewText.innerHTML = '<i class="fas fa-eye"></i> Double tap to view';
        previewText.style.cssText = `
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: rgba(0,0,0,0.8);
            color: white;
            padding: 8px 12px;
            border-radius: 20px;
            font-size: 12px;
            z-index: 10;
            pointer-events: none;
        `;

        overlay.appendChild(previewText);

        // Remove preview after 2 seconds
        setTimeout(() => {
            img.style.transform = '';
            overlay.style.opacity = '';
            if (previewText.parentNode) {
                previewText.parentNode.removeChild(previewText);
            }
        }, 2000);
    }
}

// Missing showPortfolioPreview function for mobile double-tap
function showPortfolioPreview(card, index) {
    console.log('📱 Showing portfolio preview for index:', index);

    // Show quick preview - scale up image and show overlay for 2 seconds
    const img = card.querySelector('.portfolio-img');
    const overlay = card.querySelector('.portfolio-overlay');

    if (img && overlay) {
        // Add preview animation
        img.style.transform = 'scale(1.05)';
        overlay.style.opacity = '1';

        // Show preview text
        const previewText = document.createElement('div');
        previewText.className = 'preview-text';
        previewText.innerHTML = '<i class="fas fa-eye"></i> Double tap to view';
        previewText.style.cssText = `
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: rgba(0,0,0,0.8);
            color: white;
            padding: 8px 12px;
            border-radius: 20px;
            font-size: 12px;
            z-index: 10;
            pointer-events: none;
        `;

        overlay.appendChild(previewText);

        // Remove preview after 2 seconds
        setTimeout(() => {
            img.style.transform = '';
            overlay.style.opacity = '';
            if (previewText.parentNode) {
                previewText.parentNode.removeChild(previewText);
            }
        }, 2000);
    }
}

// Toggle Portfolio Extra Items
window.togglePortfolioWorks = function() {
    const extra = document.getElementById('portfolioMore');
    const btn = document.getElementById('portfolioMoreBtn');
    
    if (extra && extra.style.display === 'none') {
        extra.style.display = 'flex';
        btn.innerHTML = 'VIEW LESS';
        
        // Re-trigger reveal animation for newly visible items
        setTimeout(() => {
            const revealElements = extra.querySelectorAll('.portfolio-card');
            revealElements.forEach(el => el.style.opacity = '1');
        }, 100);
    } else if (extra) {
        extra.style.display = 'none';
        btn.innerHTML = 'VIEW MORE WORKS';
        
        // Scroll back to portfolio section
        const portfolioSection = document.getElementById('portfolio');
        if (portfolioSection) {
            window.scrollTo({ 
                top: portfolioSection.offsetTop - 70, 
                behavior: 'smooth' 
            });
        }
    }
};

// --- Cookie Consent Logic ---
document.addEventListener('DOMContentLoaded', function() {
    const cookieBanner = document.getElementById('cookie-banner');
    const acceptBtn = document.getElementById('accept-cookies');
    const rejectBtn = document.getElementById('reject-cookies');

    // Function to show banner with a small delay
    function showBanner() {
        const consent = localStorage.getItem('cookie_consent');
        if (consent === null) {
            setTimeout(() => {
                cookieBanner.classList.add('show');
            }, 2000); // 2 second delay for better UX
        }
    }

    // Accept Cookies
    if (acceptBtn) {
        acceptBtn.addEventListener('click', () => {
            localStorage.setItem('cookie_consent', 'true');
            cookieBanner.classList.remove('show');
        });
    }

    // Reject Cookies
    if (rejectBtn) {
        rejectBtn.addEventListener('click', () => {
            localStorage.setItem('cookie_consent', 'false');
            cookieBanner.classList.remove('show');
        });
    }

    // Toggle Cookie Details Panel
    const detailsLink = document.getElementById('cookie-details-link');
    const detailsPanel = document.getElementById('cookie-details-panel');
    if (detailsLink && detailsPanel) {
        detailsLink.addEventListener('click', function() {
            const isHidden = detailsPanel.style.display === 'none';
            detailsPanel.style.display = isHidden ? 'block' : 'none';
            const label = detailsLink.querySelector('span');
            if (label) label.textContent = isHidden ? 'HIDE DETAILS' : 'SHOW DETAILS';
        });
    }

    showBanner();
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


