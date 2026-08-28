import os
import re

# Read the updated panel from index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

panel_start = index_html.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
panel_end = index_html.find('</script>', panel_start) + len('</script>')
slide_panel_code = index_html[panel_start:panel_end]

# Function to update files recursively
def update_html_files(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.html') and file != 'index.html':
                filepath = os.path.join(root, file)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if it has the panel
                p_start = content.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
                if p_start != -1:
                    p_end = content.find('</script>', p_start) + len('</script>')
                    content = content[:p_start] + slide_panel_code + content[p_end:]
                    
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"Updated {filepath}")

update_html_files('.')
