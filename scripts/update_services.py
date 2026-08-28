import os
import re

target_dir = r"c:\Users\klenny\Downloads\all domain files"

megamenu_pattern = re.compile(
    r'<a href="[^"]*#services" class="megamenu-item">\s*<div class="megamenu-icon"><i class="fas fa-globe"></i></div>\s*<div class="megamenu-text">\s*<h4>1\. Website Development</h4>.*?<a href="[^"]*#services" class="megamenu-item">\s*<div class="megamenu-icon"><i class="fas fa-rocket"></i></div>\s*<div class="megamenu-text">\s*<h4>4\. Startup &amp; Project Support</h4>.*?</div>\s*</a>',
    re.DOTALL | re.IGNORECASE
)

services_pattern = re.compile(
    r'<div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-100">\s*<div class="service-card-new premium-hover">\s*<div class="service-icon">\s*<i class="fas fa-globe"></i>\s*</div>\s*<h4 class="service-number">1\. Website Development</h4>.*?<div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-400">\s*<div class="service-card-new premium-hover">\s*<div class="service-icon">\s*<i class="fas fa-rocket"></i>\s*</div>\s*<h4 class="service-number">4\. Startup &amp; Project Support</h4>.*?</div>\s*</div>\s*</div>',
    re.DOTALL | re.IGNORECASE
)

megamenu_replacement = """<a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-laptop-code"></i></div>
                                        <div class="megamenu-text">
                                            <h4>1. Software, Web & App</h4>
                                        </div>
                                    </a>

                                    <a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-graduation-cap"></i></div>
                                        <div class="megamenu-text">
                                            <h4>2. Internship & Training</h4>
                                        </div>
                                    </a>

                                    <a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-tools"></i></div>
                                        <div class="megamenu-text">
                                            <h4>3. Service & Maintenance</h4>
                                        </div>
                                    </a>

                                    <a href="#services" class="megamenu-item">
                                        <div class="megamenu-icon"><i class="fas fa-robot"></i></div>
                                        <div class="megamenu-text">
                                            <h4>4. AI & Automation</h4>
                                        </div>
                                    </a>"""

services_replacement = """<div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-100">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-laptop-code"></i>
                                </div>
                                <h4 class="service-number">1. Software, Web & App</h4>
                            </div>
                        </div>

                        <div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-200">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-graduation-cap"></i>
                                </div>
                                <h4 class="service-number">2. Internship & Training</h4>
                            </div>
                        </div>

                        <div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-300">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-tools"></i>
                                </div>
                                <h4 class="service-number">3. Service & Maintenance</h4>
                            </div>
                        </div>

                        <div class="col-lg-3 col-md-6 mb-4 reveal fade-up delay-400">
                            <div class="service-card-new premium-hover">
                                <div class="service-icon">
                                    <i class="fas fa-robot"></i>
                                </div>
                                <h4 class="service-number">4. AI & Automation</h4>
                            </div>
                        </div>"""

for root, dirs, files in os.walk(target_dir):
    for file in files:
        if file.endswith(".html"):
            file_path = os.path.join(root, file)
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            # Need to fix links for different directories in megamenu (e.g. href="https://ourfirstcode.com/#services")
            # The regex will match `href="[^"]*#services"`
            
            new_content = megamenu_pattern.sub(megamenu_replacement, content)
            new_content = services_pattern.sub(services_replacement, new_content)

            if content != new_content:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"Updated {file_path}")

print("Done.")
