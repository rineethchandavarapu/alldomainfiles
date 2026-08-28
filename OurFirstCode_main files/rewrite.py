import re

def rewrite_story():
    file_path = r'c:\Users\klenny\Downloads\all domain files\OurFirstCode_main files\story.html'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the new CSS
    new_css = """
    <style>
        :root {
            --bg-color: #000000;
            --text-color: #ffffff;
            --accent-color: #333333;
            --glass-bg: rgba(255, 255, 255, 0.03);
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
            background: rgba(0, 0, 0, 0.7) !important;
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-bottom: 1px solid var(--glass-border);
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

        /* --- Cinematic Hero --- */
        .cinematic-hero {
            height: 100vh;
            min-height: 700px;
            position: relative;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            overflow: hidden;
        }

        .hero-bg {
            position: absolute;
            inset: 0;
            background: url('story_herov2_hologram_vision_png_1772859910653.png?v=20260309') center/cover no-repeat;
            filter: grayscale(100%) brightness(0.25);
            z-index: 0;
            transform: scale(1.05);
            animation: slowZoom 25s infinite alternate ease-in-out;
        }

        @keyframes slowZoom {
            0% { transform: scale(1.0); }
            100% { transform: scale(1.15); }
        }

        .cinematic-hero::after {
            content: '';
            position: absolute;
            inset: 0;
            background: linear-gradient(to bottom, transparent 60%, #000000 100%);
            z-index: 1;
        }

        .hero-content {
            position: relative;
            z-index: 2;
            max-width: 1000px;
            padding: 0 20px;
        }

        .hero-title {
            font-size: clamp(60px, 12vw, 140px);
            font-weight: 200;
            letter-spacing: -4px;
            margin-bottom: 20px;
            color: #ffffff;
            line-height: 1;
        }

        .hero-subtitle {
            font-size: clamp(18px, 2vw, 24px);
            font-weight: 300;
            color: #a0a0a0;
            max-width: 600px;
            margin: 0 auto;
            letter-spacing: 1px;
        }

        /* --- Minimalist Phases --- */
        .phase-section {
            padding: 150px 0;
            position: relative;
        }

        .phase-grid {
            display: grid;
            grid-template-columns: 1fr 1.2fr;
            gap: 100px;
            align-items: center;
        }

        .phase-grid.reverse {
            grid-template-columns: 1.2fr 1fr;
        }

        .phase-text {
            padding-right: 50px;
        }

        .phase-grid.reverse .phase-text {
            padding-right: 0;
            padding-left: 50px;
            order: 2;
        }

        .phase-grid.reverse .phase-image {
            order: 1;
        }

        .phase-year {
            font-size: 13px;
            font-weight: 600;
            letter-spacing: 5px;
            color: #666666;
            margin-bottom: 20px;
            display: block;
        }

        .phase-title {
            font-size: clamp(40px, 5vw, 60px);
            font-weight: 300;
            color: #ffffff;
            margin-bottom: 30px;
            line-height: 1.1;
            letter-spacing: -1px;
        }

        .phase-desc {
            font-size: 18px;
            color: #888888;
            line-height: 1.9;
            font-weight: 300;
            margin-bottom: 25px;
        }

        .phase-image {
            position: relative;
            border-radius: 2px;
            overflow: hidden;
            height: 750px;
        }

        .phase-image img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            filter: grayscale(100%) brightness(0.5);
            transition: transform 2s cubic-bezier(0.2, 0.8, 0.2, 1), filter 2s ease;
        }

        .phase-image:hover img {
            transform: scale(1.05);
            filter: grayscale(100%) brightness(0.8);
        }

        /* --- Glassmorphism Timeline --- */
        .glass-timeline {
            padding: 150px 0;
            position: relative;
        }

        .timeline-container {
            max-width: 800px;
            margin: 0 auto;
            position: relative;
            padding-top: 80px;
        }

        .timeline-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: 20px;
            width: 1px;
            height: 100%;
            background: linear-gradient(to bottom, transparent, rgba(255,255,255,0.2), transparent);
        }

        .glass-step {
            display: flex;
            align-items: flex-start;
            margin-bottom: 100px;
            position: relative;
        }

        .step-marker {
            width: 11px;
            height: 11px;
            background: #ffffff;
            border-radius: 50%;
            margin-top: 35px;
            margin-left: 15px;
            margin-right: 50px;
            box-shadow: 0 0 15px #ffffff;
            z-index: 2;
            flex-shrink: 0;
        }

        .glass-card {
            background: var(--glass-bg);
            backdrop-filter: blur(30px);
            -webkit-backdrop-filter: blur(30px);
            border: 1px solid var(--glass-border);
            border-radius: 12px;
            padding: 50px;
            flex: 1;
            transition: transform 0.5s cubic-bezier(0.2, 0.8, 0.2, 1), background 0.5s ease;
        }

        .glass-card:hover {
            transform: translateY(-10px);
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .glass-card strong {
            color: #666666;
            letter-spacing: 3px;
            font-size: 12px;
            text-transform: uppercase;
        }

        .glass-card h4 {
            font-size: 32px;
            font-weight: 200;
            color: #ffffff;
            margin: 15px 0 20px;
            letter-spacing: -1px;
        }

        .glass-card p {
            color: #888888;
            margin: 0;
            line-height: 1.8;
            font-size: 17px;
            font-weight: 300;
        }

        /* --- Animations --- */
        .reveal {
            opacity: 0;
            transform: translateY(60px);
            transition: all 1.5s cubic-bezier(0.19, 1, 0.22, 1);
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
                height: 500px;
                border-radius: 0;
            }
            .timeline-container::before {
                left: 20px;
            }
            .step-marker {
                margin-left: 15px;
                margin-right: 30px;
            }
            .glass-card {
                padding: 30px;
            }
            .hero-title {
                font-size: 60px;
            }
        }
    </style>
"""

    new_html = """
    <div class="story-page-content">
        <!-- Cinematic Hero -->
        <header class="cinematic-hero">
            <div class="hero-bg"></div>
            <div class="hero-content reveal">
                <h1 class="hero-title">STORY</h1>
                <p class="hero-subtitle">The journey of building a launchpad for innovation, from a single line of code to a global mission.</p>
            </div>
        </header>

        <!-- Phase 1: Research -->
        <section class="phase-section">
            <div class="container">
                <div class="phase-grid">
                    <div class="phase-text reveal">
                        <span class="phase-year">2022 — 2024</span>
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
        <section class="phase-section">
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
        <section class="glass-timeline">
            <div class="container">
                <div class="text-center mb-5 reveal">
                    <h2 style="font-size: clamp(30px, 4vw, 50px); font-weight: 200; color: #ffffff; letter-spacing: -1px;">The Roadmap to Tomorrow</h2>
                </div>
                <div class="timeline-container">
                    
                    <div class="glass-step reveal">
                        <div class="step-marker"></div>
                        <div class="glass-card">
                            <strong>2022 — 2024</strong>
                            <h4>Observation Phase</h4>
                            <p>Checking every detail of the technical world for 3+ years before starting to ensure our foundation was unbreakable.</p>
                        </div>
                    </div>

                    <div class="glass-step reveal">
                        <div class="step-marker"></div>
                        <div class="glass-card">
                            <strong>EARLY 2025</strong>
                            <h4>The Struggle Era</h4>
                            <p>Hardcoding the core infrastructure and overcoming the initial hurdles through thousands of hours of iteration.</p>
                        </div>
                    </div>

                    <div class="glass-step reveal">
                        <div class="step-marker"></div>
                        <div class="glass-card">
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

    # We also need to fix footer text color to look good on black
    footer_css = """
        <footer class="outer-web-footer" style="background: #000000; color: #a0a0a0; border-top: 1px solid rgba(255,255,255,0.05);">
    """
    content = re.sub(r'<footer class="outer-web-footer">', footer_css, content)
    
    # Bottom footer part
    content = re.sub(r'style="background: #fcfdff; border-top: 1px solid rgba\(0,0,0,0.05\);', 'style="background: #000000; border-top: 1px solid rgba(255,255,255,0.05);', content)

    # Replace specific text colors inside the footer
    content = re.sub(r'color: #1e293b;', 'color: #ffffff;', content)
    content = re.sub(r'color: var\(--deep-navy\);', 'color: #ffffff;', content)
    content = re.sub(r'color: var\(--slate-600\);', 'color: #a0a0a0;', content)
    content = re.sub(r'color: #666;', 'color: #666666;', content)
    
    # Also change the mobile nav panel background slightly if needed
    content = re.sub(r'background: #000000; border-bottom: 2px solid var\(--primary-blue\);', 'background: rgba(0,0,0,0.95); backdrop-filter: blur(20px); border-bottom: 1px solid rgba(255,255,255,0.1);', content)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    rewrite_story()
    print("Rewritten story.html successfully")
