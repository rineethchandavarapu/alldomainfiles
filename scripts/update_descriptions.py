import os
import re

target_dir = r"c:\Users\klenny\Downloads\all domain files"

megamenu_pattern = re.compile(
    r'<a href="[^"]*#services" class="megamenu-item">\s*<div class="megamenu-icon"><i class="fas fa-laptop-code"></i></div>\s*<div class="megamenu-text">\s*<h4>1\. Software, Web &(?:amp;)? App</h4>\s*</div>\s*</a>.*?<a href="[^"]*#services" class="megamenu-item">\s*<div class="megamenu-icon"><i class="fas fa-robot"></i></div>\s*<div class="megamenu-text">\s*<h4>4\. AI &(?:amp;)? Automation</h4>\s*</div>\s*</a>',
    re.DOTALL | re.IGNORECASE
)

services_pattern = re.compile(
    r'<div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-100">\s*<div class="service-card-new premium-hover">\s*<div class="service-icon">\s*<i class="fas fa-laptop-code"></i>\s*</div>\s*<h4 class="service-number">1\. Software, Web &(?:amp;)? App</h4>\s*</div>\s*</div>.*?<div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-400">\s*<div class="service-card-new premium-hover">\s*<div class="service-icon">\s*<i class="fas fa-robot"></i>\s*</div>\s*<h4 class="service-number">4\. AI &(?:amp;)? Automation</h4>\s*</div>\s*</div>',
    re.DOTALL | re.IGNORECASE
)

megamenu_replacement = """<a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-laptop-code"></i></div>
                                        <div class="megamenu-text">
                                            <h4>1. Software, Web &amp; App</h4>
                                            <p><strong>Custom Solutions:</strong> Tailored web and mobile apps for your business.<br>
                                                <strong>Product Development:</strong> End-to-end scalable software services.
                                            </p>
                                        </div>
                                    </a>

                                    <a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-graduation-cap"></i></div>
                                        <div class="megamenu-text">
                                            <h4>2. Internship &amp; Training</h4>
                                            <p><strong>Hands-on Internships:</strong> Learn real-world project skills.<br>
                                                <strong>Technical Training:</strong> Build modern applications from scratch.
                                            </p>
                                        </div>
                                    </a>

                                    <a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-tools"></i></div>
                                        <div class="megamenu-text">
                                            <h4>3. Service &amp; Maintenance</h4>
                                            <p><strong>Ongoing Support:</strong> Reliable maintenance to keep systems running.<br>
                                                <strong>System Upgrades:</strong> Regular updates for optimal performance.
                                            </p>
                                        </div>
                                    </a>

                                    <a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-robot"></i></div>
                                        <div class="megamenu-text">
                                            <h4>4. AI &amp; Automation</h4>
                                            <p><strong>Smart Workflows:</strong> Streamline operations with automation.<br>
                                                <strong>AI Integration:</strong> Enhance products with cutting-edge AI.
                                            </p>
                                        </div>
                                    </a>"""

services_replacement = """<div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-100">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-laptop-code"></i>
                                </div>
                                <h4 class="service-number">1. Software, Web &amp; App</h4>
                                <div class="service-details">
                                    <p><strong>1. Custom Solutions:</strong> Tailored web and mobile apps for your business.</p>
                                    <p><strong>2. Product Development:</strong> End-to-end scalable software services.</p>
                                </div>
                            </div>
                        </div>

                        <div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-200">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-graduation-cap"></i>
                                </div>
                                <h4 class="service-number">2. Internship &amp; Training</h4>
                                <div class="service-details">
                                    <p><strong>1. Hands-on Internships:</strong> Learn real-world project skills.</p>
                                    <p><strong>2. Technical Training:</strong> Build modern applications from scratch.</p>
                                </div>
                            </div>
                        </div>

                        <div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-300">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-tools"></i>
                                </div>
                                <h4 class="service-number">3. Service &amp; Maintenance</h4>
                                <div class="service-details">
                                    <p><strong>1. Ongoing Support:</strong> Reliable maintenance to keep systems running.</p>
                                    <p><strong>2. System Upgrades:</strong> Regular updates for optimal performance.</p>
                                </div>
                            </div>
                        </div>

                        <div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-400">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-robot"></i>
                                </div>
                                <h4 class="service-number">4. AI &amp; Automation</h4>
                                <div class="service-details">
                                    <p><strong>1. Smart Workflows:</strong> Streamline operations with automation.</p>
                                    <p><strong>2. AI Integration:</strong> Enhance products with cutting-edge AI.</p>
                                </div>
                            </div>
                        </div>"""

for root, dirs, files in os.walk(target_dir):
    for file in files:
        if file.endswith(".html"):
            file_path = os.path.join(root, file)
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            new_content = megamenu_pattern.sub(megamenu_replacement, content)
            new_content = services_pattern.sub(services_replacement, new_content)

            if content != new_content:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"Updated {file_path}")

print("Done.")
