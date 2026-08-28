import re

def rewrite_white():
    file_path = r'c:\Users\klenny\Downloads\all domain files\OurFirstCode_main files\story.html'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_css = """
    <style>
        :root {
            --bg-color: #ffffff;
            --text-color: #111111;
            --accent-color: #000000;
            --glass-border: rgba(255, 255, 255, 0.08);
        }

        body {
            background-color: var(--bg-color) !important;
            color: var(--text-color);
            overflow-x: hidden;
            font-family: 'Inter', sans-serif;
            margin: 0;
            padding: 0;
        }

        .navbar {
            top: 0 !important;
            background: #000000 !important;
            border-bottom: none;
        }
        
        .navbar-brand, .nav-link, .nav-link-main {
            color: #ffffff !important;
        }
        
        .navbar-toggler-icon {
            filter: invert(1);
        }

        .story-page-content {
            background-color: var(--bg-color);
            min-height: 100vh;
        }

        /* --- Hero Section --- */
        .editorial-hero {
            position: relative;
            background-color: #ffffff;
            margin-top: 80px; /* offset for fixed navbar */
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .hero-carousel {
            height: 70vh;
            min-height: 500px;
            width: 100%;
        }

        .hero-carousel img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        
        .hero-text-overlay {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            text-align: center;
            z-index: 10;
            background: #ffffff;
            padding: 50px 80px;
            border: 4px solid #000000;
        }

        .hero-title {
            font-size: clamp(40px, 6vw, 70px);
            font-weight: 800;
            color: #000000;
            letter-spacing: -2px;
            margin-bottom: 10px;
            text-transform: uppercase;
        }

        .hero-subtitle {
            font-size: clamp(16px, 2vw, 20px);
            font-weight: 400;
            color: #333333;
            max-width: 500px;
            margin: 0 auto;
        }

        /* --- Minimalist Phases --- */
        .phase-section {
            padding: 120px 0;
            position: relative;
            background: #ffffff;
            border-bottom: 1px solid #eeeeee;
        }

        .phase-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 80px;
            align-items: center;
        }

        .phase-grid.reverse {
            grid-template-columns: 1fr 1fr;
        }

        .phase-text {
            padding-right: 40px;
        }

        .phase-grid.reverse .phase-text {
            padding-right: 0;
            padding-left: 40px;
            order: 2;
        }

        .phase-grid.reverse .phase-image {
            order: 1;
        }

        .phase-year {
            font-size: 14px;
            font-weight: 700;
            letter-spacing: 3px;
            color: #000000;
            margin-bottom: 20px;
            display: inline-block;
            border-bottom: 2px solid #000000;
            padding-bottom: 5px;
        }

        .phase-title {
            font-size: clamp(36px, 4vw, 50px);
            font-weight: 700;
            color: #000000;
            margin-bottom: 25px;
            line-height: 1.1;
            letter-spacing: -1px;
        }

        .phase-desc {
            font-size: 18px;
            color: #444444;
            line-height: 1.8;
            font-weight: 400;
            margin-bottom: 20px;
        }

        .phase-image {
            position: relative;
            overflow: hidden;
            height: 600px;
        }

        .phase-image img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 1s ease;
        }

        .phase-image:hover img {
            transform: scale(1.03);
        }

        /* --- Clean Timeline --- */
        .clean-timeline {
            padding: 120px 0;
            background: #fafafa;
        }

        .timeline-container {
            max-width: 800px;
            margin: 0 auto;
            position: relative;
            padding-top: 60px;
        }

        .timeline-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: 20px;
            width: 2px;
            height: 100%;
            background: #000000;
        }

        .clean-step {
            display: flex;
            align-items: flex-start;
            margin-bottom: 80px;
            position: relative;
        }

        .step-marker {
            width: 16px;
            height: 16px;
            background: #000000;
            border-radius: 50%;
            margin-top: 30px;
            margin-left: 13px;
            margin-right: 40px;
            flex-shrink: 0;
            border: 3px solid #fafafa;
            box-shadow: 0 0 0 2px #000000;
        }

        .clean-card {
            background: #ffffff;
            border: 1px solid #e0e0e0;
            padding: 40px;
            flex: 1;
            box-shadow: 0 10px 30px rgba(0,0,0,0.03);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        .clean-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.08);
            border-color: #000000;
        }
        
        .clean-card strong {
            color: #000000;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
        }

        .clean-card h4 {
            font-size: 28px;
            font-weight: 700;
            color: #000000;
            margin: 15px 0;
            letter-spacing: -0.5px;
        }

        .clean-card p {
            color: #555555;
            margin: 0;
            line-height: 1.7;
            font-size: 16px;
        }

        /* --- Animations --- */
        .reveal {
            opacity: 0;
            transform: translateY(30px);
            transition: all 1s cubic-bezier(0.2, 0.8, 0.2, 1);
        }

        .reveal.active {
            opacity: 1;
            transform: translateY(0);
        }

        @media (max-width: 991px) {
            .phase-grid, .phase-grid.reverse {
                grid-template-columns: 1fr;
                gap: 40px;
            }
            .phase-grid.reverse .phase-text, .phase-text {
                padding: 0 20px;
            }
            .phase-image {
                height: 400px;
            }
            .hero-text-overlay {
                padding: 30px 40px;
                width: 90%;
            }
        }
    </style>
"""

    new_html = """
    <div class="story-page-content">
        <!-- Hero Section -->
        <header class="editorial-hero">
            <div id="heroCarousel" class="carousel slide hero-carousel" data-bs-ride="carousel" data-bs-interval="4000">
                <div class="carousel-inner" style="height: 100%;">
                    <div class="carousel-item active" style="height: 100%;">
                        <img src="story_herov2_hologram_vision_png_1772859910653.png?v=20260309" class="d-block w-100" alt="Visionary Roadmap">
                    </div>
                    <div class="carousel-item" style="height: 100%;">
                        <img src="story_herov2_global_connect_png_1772859928907.png?v=20260309" class="d-block w-100" alt="Global Connectivity">
                    </div>
                    <div class="carousel-item" style="height: 100%;">
                        <img src="story_hero_journey_path_add_1772856899510.png?v=20260309" class="d-block w-100" alt="Scaling Excellence">
                    </div>
                </div>
            </div>
            <div class="hero-text-overlay reveal active">
                <h1 class="hero-title">Our Story</h1>
                <p class="hero-subtitle">The journey of building a launchpad for innovation, from a single line of code to a global mission.</p>
            </div>
        </header>

        <!-- Phase 1: Research -->
        <section class="phase-section">
            <div class="container">
                <div class="phase-grid">
                    <div class="phase-text reveal">
                        <span class="phase-year">2022 - 2024</span>
                        <h2 class="phase-title">The Observation Phase</h2>
                        <p class="phase-desc">Before the first line of official code was written, we spent over three years checking everything. We analyzed industry trends, mastered technical stacks, and studied the struggles of small businesses and students.</p>
                        <p class="phase-desc">This deep research was the foundation of OurFirstCode. We didn't want to just be another agency; we wanted to build something that truly solved problems.</p>
                    </div>
                    <div class="phase-image reveal">
                        <img src="observation_phase_market_charts_png_1772859783401.png?v=20260309" alt="Observation Phase">
                    </div>
                </div>
            </div>
        </section>

        <!-- Phase 2: Struggle -->
        <section class="phase-section">
            <div class="container">
                <div class="phase-grid reverse">
                    <div class="phase-text reveal">
                        <span class="phase-year">EARLY 2025</span>
                        <h2 class="phase-title">The Struggle Era</h2>
                        <p class="phase-desc">Starting in Dec 2025 was just the beginning. The real work began long before, with countless late-night coding sessions and hurdles. We hardcoded every infrastructure piece, overcoming bugs and technical limitations with pure persistence.</p>
                        <p class="phase-desc">Many struggles were met with innovation. We learned that every error was a lesson, and every failure was a stepping stone toward the scalable solutions we provide today.</p>
                    </div>
                    <div class="phase-image reveal">
                        <img src="struggle_coding_story_1772854743008.png?v=20260309" alt="Struggle Era">
                    </div>
                </div>
            </div>
        </section>

        <!-- Phase 3: Launch -->
        <section class="phase-section" style="border-bottom: none;">
            <div class="container">
                <div class="phase-grid">
                    <div class="phase-text reveal">
                        <span class="phase-year">DEC 2025</span>
                        <h2 class="phase-title">Mission Launch</h2>
                        <p class="phase-desc">Official registration marked the birth of OurFirstCode as an MSME recognized entity. We scaled our operations, launched our first wave of digital products, and opened our doors to the next generation of innovators.</p>
                        <p class="phase-desc">Today, we continue to grow, helping businesses navigate the digital world and providing students with the real-world skills they need to succeed.</p>
                    </div>
                    <div class="phase-image reveal">
                        <img src="launch_success_story_1772854762024.png?v=20260309" alt="Mission Launch">
                    </div>
                </div>
            </div>
        </section>

        <!-- Roadmap Timeline -->
        <section class="clean-timeline">
            <div class="container">
                <div class="text-center mb-5 reveal">
                    <h2 style="font-size: clamp(30px, 4vw, 45px); font-weight: 700; color: #000000; letter-spacing: -1px;">The Roadmap to Tomorrow</h2>
                </div>
                <div class="timeline-container">
                    
                    <div class="clean-step reveal">
                        <div class="step-marker"></div>
                        <div class="clean-card">
                            <strong>2022 - 2024</strong>
                            <h4>Observation Phase</h4>
                            <p>Checking every detail of the technical world for 3+ years before starting to ensure our foundation was unbreakable.</p>
                        </div>
                    </div>

                    <div class="clean-step reveal">
                        <div class="step-marker"></div>
                        <div class="clean-card">
                            <strong>EARLY 2025</strong>
                            <h4>The Struggle Era</h4>
                            <p>Hardcoding the core infrastructure and overcoming the initial hurdles through thousands of hours of iteration.</p>
                        </div>
                    </div>

                    <div class="clean-step reveal">
                        <div class="step-marker"></div>
                        <div class="clean-card">
                            <strong>DEC 2025</strong>
                            <h4>Mission Launch</h4>
                            <p>Official registration and first wave of project deployments, bringing our vision to the real world.</p>
                        </div>
                    </div>

                </div>
            </div>
        </section>
"""

    # Replace <style> block
    content = re.sub(r'<style>.*?</style>', new_css, content, flags=re.DOTALL)

    # Replace <div class="story-page-content">... to <!-- Footer -->
    content = re.sub(r'<div class="story-page-content">.*?<!-- Footer -->', new_html + '\n        <!-- Footer -->', content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    rewrite_white()
    print("Rewritten white layout successfully")
