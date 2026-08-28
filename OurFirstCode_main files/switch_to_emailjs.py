import os

new_submit_logic = """const templateParams = {
                from_name: data.name,
                reply_to: data.email,
                email: data.email,
                phone: data.phone,
                company: data.company,
                service: data.service,
                budget: data.budget,
                duration: data.duration,
                message: `QUICK QUOTE REQUEST
===================
Name: ${data.name}
Email: ${data.email}
Phone: ${data.phone}
Company: ${data.company}
Service Needed: ${data.service}
Expected Duration: ${data.duration}
Estimated Budget: ${data.budget}
Requirements: ${data.message}
===================`
            };

            if (typeof emailjs === 'undefined') {
                console.error("EmailJS not loaded");
                alert("Submission system is currently unavailable. Please try again later.");
                btn.disabled = false;
                btn.textContent = 'Submit Request';
                return;
            }

            emailjs.send("service_2euy4w8", "template_ln9c4fh", templateParams)
            .then(() => {
                btn.style.display = 'none';
                success.style.display = 'block';
            })
            .catch((error) => {
                console.error('Error:', error);
                alert('A network error occurred. Please try again later.');
                btn.disabled = false;
                btn.textContent = 'Submit Request';
            });"""

for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception:
                continue
                
            start_webhook = content.find('const WEBHOOK_URL')
            if start_webhook != -1:
                end_webhook = content.find('});\n        }', start_webhook)
                if end_webhook != -1:
                    content = content[:start_webhook] + new_submit_logic + content[end_webhook+4:]
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"Updated {filepath}")
