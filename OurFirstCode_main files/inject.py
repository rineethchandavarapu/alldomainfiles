import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

with open('background-paths-snippet.html', 'r', encoding='utf-8') as f:
    snippet = f.read()

new_content = re.sub(
    r'<!-- Falling Pattern Background -->.*?<div class="hero-video-overlay"></div>',
    '<!-- Background Paths Background -->\n' + snippet + '\n        <!-- Overlay to ensure text readability -->\n        <div class="hero-video-overlay"></div>',
    content,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
print('Injected successfully')
