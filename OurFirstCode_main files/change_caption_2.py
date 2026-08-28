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
            
            old_caption = 'Intelligent Automation for Scalable Growth.'
            new_caption = 'Driving Scalable Growth Through Intelligent Automation'
            
            if old_caption in content:
                content = content.replace(old_caption, new_caption)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
