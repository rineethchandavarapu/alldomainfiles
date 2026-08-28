import os
import re

# Read index.html to extract the form
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

panel_start = index_html.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
panel_end = index_html.find('</script>', panel_start) + len('</script>')

if panel_start != -1 and panel_end != -1:
    panel_code = index_html[panel_start:panel_end]
else:
    print("Error: Could not find panel code in index.html")
    exit(1)

# Extract CSS and JS
style_start = panel_code.find('<style>')
script_start = panel_code.find('<script>')
html_code = panel_code[:style_start]
css_code = panel_code[style_start:script_start]
js_code = panel_code[script_start:]

# Modify HTML to be a full page layout rather than a sliding overlay
# Remove slideQuoteOverlay
html_code = re.sub(r'<div id="slideQuoteOverlay".*?</div>\s*', '', html_code, flags=re.DOTALL)
# Remove position: fixed, transform, etc from slideQuotePanel
html_code = html_code.replace('id="slideQuotePanel" style="', 'id="quotePageContainer" style="')
html_code = html_code.replace('position: fixed; top: 0; right: 0; width: 100vw; height: 100vh;', 'width: 100vw; min-height: 100vh;')
html_code = html_code.replace('transform: translateX(100%); transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);', '')
html_code = html_code.replace('z-index: 999999;', '')

# Change close button to navigate back to index
html_code = html_code.replace('onclick="closeQuotePanel()"', 'onclick="window.location.href=\'index.html\'"')

# Remove closeQuotePanel and openQuotePanel from JS
js_code = re.sub(r'function openQuotePanel\(\) \{.*?\n        \}', '', js_code, flags=re.DOTALL)
js_code = re.sub(r'function closeQuotePanel\(\) \{.*?\n        \}', '', js_code, flags=re.DOTALL)
js_code = re.sub(r"document\.getElementById\('slideQuoteOverlay'\)\.addEventListener\('click', closeQuotePanel\);", '', js_code)

# Assemble quote.html
quote_html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Request a Quote | OurFirstCode</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800;900&family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <link rel="icon" href="favicon.ico" type="image/x-icon">
    <style>
        body {{ margin: 0; padding: 0; overflow-x: hidden; font-family: 'Plus Jakarta Sans', sans-serif; background: #f8fafc; }}
    </style>
    {css_code}
</head>
<body>
    {html_code}
    {js_code}
</body>
</html>
"""

with open('quote.html', 'w', encoding='utf-8') as f:
    f.write(quote_html_content)
print("Created quote.html successfully.")

# Clean up all HTML files
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html') and file != 'quote.html':
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            modified = False
            
            # Remove panel block
            p_start = content.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
            if p_start != -1:
                p_end = content.find('</script>', p_start) + len('</script>')
                content = content[:p_start] + content[p_end:]
                modified = True
            
            # Replace links
            if 'onclick="openQuotePanel()"' in content:
                content = content.replace('onclick="openQuotePanel()"', 'onclick="window.location.href=\'quote.html\'"')
                modified = True
            
            if modified:
                # Remove any leftover blank lines caused by deletion
                content = re.sub(r'\n\s*\n\s*</body>', '\n</body>', content)
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Cleaned up {filepath}")
