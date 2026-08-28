import os
import re

for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception:
                continue
                
            modified = False
            
            # Add onchange to select
            old_select = '<select id="qService" required>'
            new_select = '<select id="qService" required onchange="toggleCustomService(this)">'
            if old_select in content:
                content = content.replace(old_select, new_select)
                modified = True
                
            # Add the hidden input right below the select
            old_select_end = '</select>\n                        </div>'
            new_select_end = '</select>\n                            <input type="text" id="qServiceOther" placeholder="Please specify..." style="display: none; margin-top: 12px;">\n                        </div>'
            if old_select_end in content and 'qServiceOther' not in content:
                content = content.replace(old_select_end, new_select_end)
                modified = True
                
            # Update closeQuotePanel
            old_close = "if(btn) { btn.style.display = 'block'; btn.disabled = false; btn.textContent = 'Submit Request'; }"
            new_close = "if(btn) { btn.style.display = 'block'; btn.disabled = false; btn.textContent = 'Submit Request'; }\n                const otherInput = document.getElementById('qServiceOther');\n                if(otherInput) { otherInput.style.display = 'none'; otherInput.required = false; }"
            if old_close in content and 'otherInput.style.display' not in content:
                content = content.replace(old_close, new_close)
                modified = True
                
            # Add toggleCustomService function
            old_prev_step = "function prevQuoteStep() {"
            new_prev_step = "function toggleCustomService(selectEl) {\n            const otherInput = document.getElementById('qServiceOther');\n            if (selectEl.value === 'Other') {\n                otherInput.style.display = 'block';\n                otherInput.required = true;\n            } else {\n                otherInput.style.display = 'none';\n                otherInput.required = false;\n                otherInput.value = '';\n            }\n        }\n\n        function prevQuoteStep() {"
            if old_prev_step in content and 'function toggleCustomService' not in content:
                content = content.replace(old_prev_step, new_prev_step)
                modified = True
                
            # Update submitQuoteForm logic
            old_submit = "const service = document.getElementById('qService').value;\n\n            if (!service) {\n                alert('Please select a service.');\n                return;\n            }"
            new_submit = "let service = document.getElementById('qService').value;\n\n            if (!service) {\n                alert('Please select a service.');\n                return;\n            }\n            if (service === 'Other') {\n                const customService = document.getElementById('qServiceOther').value.trim();\n                if (!customService) {\n                    alert('Please specify the custom service needed.');\n                    return;\n                }\n                service = 'Other: ' + customService;\n            }"
            if old_submit in content:
                content = content.replace(old_submit, new_submit)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
