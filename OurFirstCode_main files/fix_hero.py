import os
import re

# 1. Revert paragraph in quote panel (all html files)
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception:
                continue
                
            modified = False
            
            # Remove the paragraph
            para = '<p style="color: rgba(255,255,255,0.85); font-size: 1.05rem; line-height: 1.6; margin: 0 0 32px 0; font-weight: 400; font-family: \'Plus Jakarta Sans\', sans-serif;">Empowering businesses with AI-driven automation and intelligent workflows to optimize operations, enhance efficiency, and scale with confidence.</p>'
            if para in content:
                content = content.replace(para, '')
                modified = True
                
            # Revert the h2 margin
            old_h2 = '<h2 style="font-size: 3.5rem; font-weight: 400; color: #fff; margin: 0 0 16px; line-height: 1.1; font-family: \'Playfair Display\', serif;">Digital & AI that <br><i style="font-style: italic;">scales with you</i></h2>\n                    '
            new_h2 = '<h2 style="font-size: 3.5rem; font-weight: 400; color: #fff; margin: 0 0 30px; line-height: 1.1; font-family: \'Playfair Display\', serif;">Digital & AI that <br><i style="font-style: italic;">scales with you</i></h2>'
            if old_h2 in content:
                content = content.replace(old_h2, new_h2)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Reverted quote panel in {filepath}")

# 2. Update hero in index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

# Replace title-tagline
index_content = re.sub(
    r'<span class="title-tagline">.*?</span>',
    '<span class="title-tagline">Driving Scalable Growth Through Intelligent Automation</span>',
    index_content,
    flags=re.DOTALL
)

# Replace hero-description
index_content = re.sub(
    r'<p class="hero-description">.*?</p>',
    '<p class="hero-description">\n                            Empowering businesses with AI-driven automation and intelligent workflows to optimize operations, enhance efficiency, and scale with confidence.\n                        </p>',
    index_content,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_content)
print("Updated hero in index.html")
