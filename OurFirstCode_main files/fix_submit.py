import os

new_next_step = """function nextQuoteStep() {
            // Validate all fields in Step 1 before proceeding
            const step1Inputs = document.getElementById('qStep1').querySelectorAll('input, select, textarea');
            for (let i = 0; i < step1Inputs.length; i++) {
                if (!step1Inputs[i].checkValidity()) {
                    step1Inputs[i].reportValidity();
                    return;
                }
            }
            
            // Proceed to next step
            document.getElementById('qStep1').style.display = 'none';
            document.getElementById('qStep2').style.display = 'block';
            const indicator = document.getElementById('qStepIndicator');
            if (indicator) indicator.innerText = 'Step 2 of 2';
        }"""

for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception:
                continue
                
            # Extract the old nextQuoteStep
            start_idx = content.find('function nextQuoteStep() {')
            if start_idx != -1:
                end_idx = content.find('function prevQuoteStep() {', start_idx)
                if end_idx != -1:
                    content = content[:start_idx] + new_next_step + '\n\n        ' + content[end_idx:]
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"Fixed {filepath}")
