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
            
            target_str = 'scales with you</i></h2>'
            insert_str = '\n                    <p style="color: rgba(255,255,255,0.85); font-size: 1.05rem; line-height: 1.6; margin-top: -15px; margin-bottom: 30px; font-family: \'Plus Jakarta Sans\', sans-serif;">Empowering businesses with AI-driven automation and intelligent workflows to optimize operations, enhance efficiency, and scale with confidence.</p>'
            
            if target_str in content and 'Empowering businesses with AI-driven automation' not in content:
                content = content.replace(target_str, target_str + insert_str)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
