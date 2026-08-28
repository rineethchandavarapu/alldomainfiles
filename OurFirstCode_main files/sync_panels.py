import os
import re

# 1. Extract the perfect panel code from index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

panel_start = index_html.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
if panel_start == -1:
    print("Error: Could not find panel in index.html")
    exit(1)
    
# Find the end of the script tag for the panel
panel_end = index_html.find('</script>', panel_start) + len('</script>')
slide_panel_code = index_html[panel_start:panel_end]

# 2. Walk through all HTML files
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html') and file != 'index.html':
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception as e:
                print(f"Skipping {filepath} due to read error: {e}")
                continue
                
            modified = False
            
            # Update links just in case
            if 'href="quote.html"' in content:
                content = content.replace('href="quote.html"', 'onclick="openQuotePanel()"')
                modified = True
            if "window.location.href='quote.html'" in content:
                content = content.replace("window.location.href='quote.html'", "openQuotePanel()")
                modified = True
            
            # Check if panel exists
            p_start = content.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
            if p_start != -1:
                # Replace existing panel
                p_end = content.find('</script>', p_start) + len('</script>')
                content = content[:p_start] + slide_panel_code + content[p_end:]
                modified = True
                print(f"Updated panel in {filepath}")
            else:
                # Inject new panel before </body>
                # Use regex to find </body> case-insensitively
                body_match = re.search(r'</body>', content, re.IGNORECASE)
                if body_match:
                    content = content[:body_match.start()] + slide_panel_code + '\n' + content[body_match.start():]
                    modified = True
                    print(f"Injected panel into {filepath}")
                else:
                    print(f"Warning: No </body> tag found in {filepath}")
                    
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
