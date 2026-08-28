import os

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
            new_select_end = '</select>\n                            <input type="text" id="qServiceOther" placeholder="Please specify your custom service..." style="display: none; margin-top: 12px; width: 100%; padding: 12px 16px; border-radius: 8px; border: 1px solid #e2e8f0; font-family: \'Plus Jakarta Sans\', sans-serif;">\n                        </div>'
            if old_select_end in content and 'qServiceOther' not in content:
                content = content.replace(old_select_end, new_select_end)
                modified = True
                
            # Update closeQuotePanel
            old_close = "document.getElementById('qStepIndicator').innerText = 'Step 1 of 2';\n            }, 400);"
            new_close = "document.getElementById('qStepIndicator').innerText = 'Step 1 of 2';\n                const otherInput = document.getElementById('qServiceOther');\n                if(otherInput) { otherInput.style.display = 'none'; otherInput.required = false; }\n            }, 400);"
            if old_close in content and 'otherInput.style.display' not in content:
                content = content.replace(old_close, new_close)
                modified = True
                
            # Add toggleCustomService function
            old_prev_step = "function prevQuoteStep() {"
            new_prev_step = "function toggleCustomService(selectEl) {\n            const otherInput = document.getElementById('qServiceOther');\n            if (selectEl.value === 'Other') {\n                otherInput.style.display = 'block';\n                otherInput.required = true;\n            } else {\n                otherInput.style.display = 'none';\n                otherInput.required = false;\n                otherInput.value = '';\n            }\n        }\n\n        function prevQuoteStep() {"
            if old_prev_step in content and 'function toggleCustomService' not in content:
                content = content.replace(old_prev_step, new_prev_step)
                modified = True
                
            # Update templateParams formatting in submitQuoteForm to include custom service logic
            old_service_param = "service: data.service,"
            
            # Since data.service is populated directly from qService, we should intercept it before templateParams
            old_submit_start = "let service = document.getElementById('qService').value;"
            new_submit_start = "let service = document.getElementById('qService').value;\n            if (service === 'Other') {\n                const customService = document.getElementById('qServiceOther').value.trim();\n                if (!customService) {\n                    alert('Please specify the custom service needed.');\n                    return;\n                }\n                service = 'Other: ' + customService;\n            }"
            
            # Note: switch_to_emailjs.py actually removed `const service = document.getElementById('qService').value;` 
            # and just used `data.service` which uses `document.getElementById('qService').value` directly.
            
            # So I need to fix how data object is built
            old_data_service = "service: document.getElementById('qService').value,"
            new_data_service = "service: document.getElementById('qService').value === 'Other' ? 'Other: ' + (document.getElementById('qServiceOther') ? document.getElementById('qServiceOther').value : '') : document.getElementById('qService').value,"
            if old_data_service in content:
                content = content.replace(old_data_service, new_data_service)
                modified = True
                
            if modified:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
