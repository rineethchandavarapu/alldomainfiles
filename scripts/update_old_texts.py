import os
import re

target_dir = r"c:\Users\klenny\Downloads\all domain files"

footer_pattern = re.compile(
    r'specializing in web\s*development,\s*mobile applications,\s*and providing comprehensive\s*internship\s*training programs\.',
    re.IGNORECASE | re.DOTALL
)
footer_replacement = "specializing in custom software, AI automation, service maintenance, and providing comprehensive internship training programs."

team_pattern = re.compile(
    r'professional web development and internships',
    re.IGNORECASE
)
team_replacement = "professional software development and internships"

for root, dirs, files in os.walk(target_dir):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            modified = False
            
            if footer_pattern.search(content):
                content = footer_pattern.sub(footer_replacement, content)
                modified = True
                
            if team_pattern.search(content):
                content = team_pattern.sub(team_replacement, content)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated content in {filepath}")
