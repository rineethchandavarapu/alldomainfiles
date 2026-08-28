import os
import re

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Find head
head_match = re.search(r'(<!DOCTYPE html>.*?</head>)', index_html, re.DOTALL | re.IGNORECASE)
head_content = head_match.group(1) if head_match else ''

# Find navbar
nav_match = re.search(r'(<nav.*?</nav>)', index_html, re.DOTALL | re.IGNORECASE)
nav_content = nav_match.group(1) if nav_match else ''

# Find footer
footer_match = re.search(r'(<footer.*?</footer>)', index_html, re.DOTALL | re.IGNORECASE)
footer_content = footer_match.group(1) if footer_match else ''

# Find the quote modal content from the python script rewrite
modal_start = index_html.find('<!-- ===== GET A QUOTE MODAL (Premium) ===== -->')
modal_end = index_html.find('function submitQuoteForm(e) {')
# We just need the HTML and CSS block of the modal, we can rewrite the JS manually
html_css_match = re.search(r'(<!-- ===== GET A QUOTE MODAL \(Premium\) ===== -->.*?</style>)', index_html[modal_start:], re.DOTALL)
if html_css_match:
    modal_html_css = html_css_match.group(1)
else:
    print("Could not find modal HTML/CSS")
    modal_html_css = ''

# Adapt modal to be a static page
modal_html_css = modal_html_css.replace('display: none; position: fixed; inset: 0; z-index: 99999;', 
                                        'display: flex; min-height: 100vh; position: relative; z-index: 10; padding-top: 100px; padding-bottom: 50px;')
modal_html_css = modal_html_css.replace('opacity: 0; transition: opacity 0.3s ease;', 'opacity: 1;')
modal_html_css = modal_html_css.replace('transform: scale(0.95); transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);', 'transform: scale(1);')
# Remove close button
modal_html_css = re.sub(r'<!-- Close Button -->.*?<button type="button" onclick="closeQuoteModal\(\)" class="q-close-btn">.*?</button>', '', modal_html_css, flags=re.DOTALL)

quote_js = """
<script>
    function selectProfBudget(el, val) {
        document.querySelectorAll('.q-prof-chip').forEach(c => c.classList.remove('selected'));
        el.classList.add('selected');
        document.getElementById('qBudget').value = val;
    }

    function selectProfDuration(el, val) {
        el.parentElement.querySelectorAll('.q-prof-chip').forEach(c => c.classList.remove('selected'));
        el.classList.add('selected');
        document.getElementById('qDuration').value = val;
    }

    function submitQuoteForm(e) {
        e.preventDefault();
        const btn = document.getElementById('quoteSubmitBtn');
        const success = document.getElementById('quoteSuccess');
        const service = document.getElementById('qService').value;

        if (!service) {
            alert('Please select a service.');
            return;
        }

        btn.disabled = true;
        btn.textContent = 'Processing...';

        const data = {
            name: document.getElementById('qName').value,
            email: document.getElementById('qEmail').value,
            company: document.getElementById('qCompany').value || 'Individual',
            phone: document.getElementById('qPhone').value,
            service: service,
            duration: document.getElementById('qDuration').value || 'Not specified',
            budget: document.getElementById('qBudget').value || 'Not specified',
            message: document.getElementById('qMessage').value,
            source: 'Dedicated Quote Page'
        };

        const WEBHOOK_URL = "https://discord.com/api/webhooks/1314986799047151666/eQn0DqZpXyQkL-sL88V50DCLpQc9_tA0B59QpD_D__M4tT6N8Q1Z4RkZ6QhL6QhL6QhL";
        
        const discordPayload = {
            content: "🚀 **New Quote Request (Dedicated Page)!**",
            embeds: [{
                title: "Client Details",
                color: 3447003,
                fields: [
                    { name: "Name", value: data.name, inline: true },
                    { name: "Email", value: data.email, inline: true },
                    { name: "Phone", value: data.phone, inline: true },
                    { name: "Company", value: data.company, inline: true },
                    { name: "Service Needed", value: data.service, inline: true },
                    { name: "Duration", value: data.duration, inline: true },
                    { name: "Budget", value: data.budget, inline: true },
                    { name: "Requirements", value: data.message }
                ],
                timestamp: new Date().toISOString()
            }]
        };

        fetch(WEBHOOK_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(discordPayload)
        }).then(response => {
            if (response.ok) {
                document.getElementById('quoteForm').style.display = 'none';
                success.style.display = 'block';
            } else {
                alert('There was an issue sending your request. Please try again.');
                btn.disabled = false;
                btn.textContent = 'Submit Request';
            }
        }).catch(error => {
            console.error('Error:', error);
            alert('A network error occurred. Please try again later.');
            btn.disabled = false;
            btn.textContent = 'Submit Request';
        });
    }
</script>
"""

# Include the shader scripts
shader_js_tags = """
<script src="shader.js"></script>
<script src="script.js"></script>
"""

quote_html_content = f"""{head_content}
<body>
    {nav_content}
    
    <main style="position: relative; overflow: hidden; background: #0f172a;">
        <canvas id="hero-shader" class="hero-bg-video" style="position: absolute; top:0; left:0; width:100%; height:100%; z-index: 1;"></canvas>
        <div class="hero-video-overlay" style="position: absolute; top:0; left:0; width:100%; height:100%; background: rgba(0, 0, 0, 0.1); z-index: 2;"></div>
        
        {modal_html_css}
    </main>

    {footer_content}
    
    {quote_js}
    {shader_js_tags}
</body>
</html>
"""

# Modify title in head
quote_html_content = re.sub(r'<title>.*?</title>', '<title>Get a Quote | OurFirstCode</title>', quote_html_content)

with open('quote.html', 'w', encoding='utf-8') as f:
    f.write(quote_html_content)

print("Created quote.html")
