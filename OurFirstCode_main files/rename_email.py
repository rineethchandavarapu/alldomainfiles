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
                
            if 'Work email address' in content:
                content = content.replace(
                    '<label>Work email address <span style="color:#ef4444">*</span></label>',
                    '<label>Email <span style="color:#ef4444">*</span></label>'
                )
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
