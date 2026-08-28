import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace everything from <!-- Background Paths Background --> to <div class="hero-video-overlay"></div>
new_content = re.sub(
    r'<!-- Background Paths Background -->.*?<div class="hero-video-overlay"></div>',
    '<!-- Human Background Video -->\n        <video autoplay loop muted playsinline class="hero-bg-video">\n            <source src="https://videos.pexels.com/video-files/3163534/3163534-hd_1920_1080_30fps.mp4" type="video/mp4">\n        </video>\n        <!-- Overlay to ensure text readability -->\n        <div class="hero-video-overlay"></div>',
    content,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
print('Reverted successfully')
