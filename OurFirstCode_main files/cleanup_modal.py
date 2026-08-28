import re
import os

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Remove the entire modal HTML/CSS/JS block
modal_start = index_html.find('<!-- ===== GET A QUOTE MODAL (Premium) ===== -->')
modal_end = index_html.find('</script>', modal_start) + len('</script>')
if modal_start != -1 and modal_end != -1:
    index_html = index_html[:modal_start] + index_html[modal_end:]

# Update the hero button
index_html = index_html.replace(
    '<button id="heroQuoteBtn" class="btn btn-quote">GET A QUOTE</button>',
    '<button id="heroQuoteBtn" class="btn btn-quote" onclick="window.location.href=\'quote.html\'">GET A QUOTE</button>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)
print("Cleaned up index.html")

# 2. Update script.js
with open('script.js', 'r', encoding='utf-8') as f:
    script_js = f.read()

# Remove the heroQuoteBtn event listener
# It looks like:
# const heroQuoteBtn = document.getElementById('heroQuoteBtn');
# if (heroQuoteBtn) {
#     heroQuoteBtn.addEventListener('click', function (e) {
#         e.preventDefault();
#         if (typeof openQuoteModal === 'function') openQuoteModal();
#     });
#     heroQuoteBtn.addEventListener('touchstart', function (e) { ... });
# }

script_js = re.sub(
    r"const heroQuoteBtn = document\.getElementById\('heroQuoteBtn'\);.*?if \(heroQuoteBtn\) \{.*?\n\s*\}.*?\n",
    "",
    script_js,
    flags=re.DOTALL
)

with open('script.js', 'w', encoding='utf-8') as f:
    f.write(script_js)
print("Cleaned up script.js")

# 3. Check other HTML files for Get a Quote links and update them to point to quote.html
html_files = [f for f in os.listdir('.') if f.endswith('.html') and f != 'quote.html']
for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modified = False
    
    # Check for Get a Quote links that just have # or call openQuoteModal()
    if 'onclick="openQuoteModal()"' in content:
        content = content.replace('onclick="openQuoteModal()"', 'onclick="window.location.href=\'quote.html\'"')
        modified = True
    
    if '<button id="heroQuoteBtn" class="btn btn-quote">GET A QUOTE</button>' in content:
        content = content.replace(
            '<button id="heroQuoteBtn" class="btn btn-quote">GET A QUOTE</button>',
            '<button id="heroQuoteBtn" class="btn btn-quote" onclick="window.location.href=\'quote.html\'">GET A QUOTE</button>'
        )
        modified = True
        
    if modified:
        with open(hf, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated links in {hf}")
