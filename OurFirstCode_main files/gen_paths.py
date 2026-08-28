import random

def generate_paths(position):
    paths_html = ""
    for i in range(36):
        d = f"M-{380 - i * 5 * position} -{189 + i * 6}C-{380 - i * 5 * position} -{189 + i * 6} -{312 - i * 5 * position} {216 - i * 6} {152 - i * 5 * position} {343 - i * 6}C{616 - i * 5 * position} {470 - i * 6} {684 - i * 5 * position} {875 - i * 6} {684 - i * 5 * position} {875 - i * 6}"
        width = 0.5 + i * 0.03
        opacity = 0.1 + i * 0.03
        duration = 20 + random.random() * 10
        paths_html += f'<path d="{d}" stroke="white" stroke-width="{width}" stroke-opacity="{opacity}" pathLength="1" style="animation: drawPath {duration}s linear infinite;" fill="none" />\n'
    return paths_html

svg1 = f'<svg class="bg-paths-svg" viewBox="0 0 696 316" preserveAspectRatio="none">{generate_paths(1)}</svg>'
svg2 = f'<svg class="bg-paths-svg" viewBox="0 0 696 316" preserveAspectRatio="none">{generate_paths(-1)}</svg>'

css = """
.background-paths-container {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background-color: #000000;
    pointer-events: none;
    z-index: 0;
}
.bg-paths-svg {
    position: absolute;
    width: 100%;
    height: 100%;
}
@keyframes drawPath {
    0% {
        stroke-dasharray: 0.3 1;
        stroke-dashoffset: 0;
        opacity: 0.3;
    }
    50% {
        stroke-dasharray: 1 1;
        stroke-dashoffset: -1;
        opacity: 0.6;
    }
    100% {
        stroke-dasharray: 0.3 1;
        stroke-dashoffset: 0;
        opacity: 0.3;
    }
}
"""

html = f"""
<style>{css}</style>
<div class="background-paths-container">
    {svg1}
    {svg2}
</div>
"""
with open("background-paths-snippet.html", "w") as f:
    f.write(html)
print("Generated background-paths-snippet.html")
