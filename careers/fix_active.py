import re

file_path = r"c:\Users\klenny\Downloads\all domain files\careers\style.css"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# We want to keep :hover styles if they exist, but remove active background
# Let's just find the exact blocks in style.css and remove the background, border, box-shadow for .active

# Block 1:
# .navbar-nav .nav-link:hover,
# .navbar-nav .nav-link.active {
#     color: #4a90e2 !important;
#     background: rgba(74, 144, 226, 0.2) !important;
#     border: 1px solid rgba(74, 144, 226, 0.4);
#     border-radius: 6px;
#     box-shadow: 0 0 15px rgba(74, 144, 226, 0.4);
#     text-shadow: 0 0 10px rgba(74, 144, 226, 0.8);

def replace_active_background(match):
    text = match.group(0)
    # If the user says "only make it like when i touch", it means they DO want the hover state.
    # So we should split the rule.
    # But for now, let's just make the .active rule transparent, and if :hover is combined, we split them.
    return text

# Actually, it's easier to just do a string replace for the specific blocks.
content = re.sub(
    r'\.navbar-nav \.nav-link:hover,\s*\.navbar-nav \.nav-link\.active\s*\{.*?\}(?=\s*\n)',
    r'''.navbar-nav .nav-link:hover {
    color: #4ade80 !important;
    background: rgba(74, 144, 226, 0.1) !important;
    border: 1px solid rgba(74, 144, 226, 0.3) !important;
    border-radius: 6px;
    box-shadow: 0 0 10px rgba(74, 144, 226, 0.2);
}
.navbar-nav .nav-link.active {
    color: #4ade80 !important;
    background: transparent !important;
    border: 1px solid transparent !important;
    box-shadow: none !important;
}''',
    content,
    flags=re.DOTALL
)

content = re.sub(
    r'\.navbar-nav \.nav-link\.active\s*\{\s*color:\s*#[^\n]*\n\s*background-color:\s*rgba[^\n]*\n\s*border:\s*[^\n]*\n\s*border-radius:\s*[^\n]*\n\s*box-shadow:\s*[^\n]*\n\s*\}',
    r'''.navbar-nav .nav-link.active {
        color: #4ade80 !important;
        background-color: transparent !important;
        border: 1px solid transparent !important;
        box-shadow: none !important;
    }''',
    content,
    flags=re.DOTALL
)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done style.css")

