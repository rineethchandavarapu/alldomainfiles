import os
import glob
import re

old_init = """    <script type="text/javascript">
        (function () {
            emailjs.init("Pc3-YN1x7FNVsSx6M");
        })();
    </script>"""

new_init = """    <script type="text/javascript">
        window.addEventListener('load', function() {
            if (typeof emailjs !== 'undefined') {
                emailjs.init({ publicKey: "Pc3-YN1x7FNVsSx6M" });
            } else {
                console.warn("EmailJS deferred or not loaded yet.");
            }
        });
    </script>"""

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if old_init in content:
        content = content.replace(old_init, new_init)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Updated {file}')
    else:
        # Regex fallback
        content, count = re.subn(r'<script type="text/javascript">\s*\(\s*function\s*\(\)\s*\{\s*emailjs\.init\("Pc3-YN1x7FNVsSx6M"\);\s*\}\)\(\);\s*</script>', new_init, content)
        if count > 0:
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'Updated {file} via regex')
