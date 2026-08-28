import os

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
            
            old_h2 = '<h2 style="font-size: 3.5rem; font-weight: 400; color: #fff; margin: 0 0 30px; line-height: 1.1; font-family: \'Playfair Display\', serif;">Digital & AI that <br><i style="font-style: italic;">scales with you</i></h2>'
            new_h2 = '<h2 style="font-size: 3.5rem; font-weight: 400; color: #fff; margin: 0 0 16px; line-height: 1.1; font-family: \'Playfair Display\', serif;">Digital & AI that <br><i style="font-style: italic;">scales with you</i></h2>\n                    <p style="color: rgba(255,255,255,0.85); font-size: 1.05rem; line-height: 1.6; margin: 0 0 32px 0; font-weight: 400; font-family: \'Plus Jakarta Sans\', sans-serif;">Empowering businesses with AI-driven automation and intelligent workflows to optimize operations, enhance efficiency, and scale with confidence.</p>'
            
            if old_h2 in content:
                content = content.replace(old_h2, new_h2)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
