import os
import re

slide_panel_code = """
    <!-- ===== SLIDE-OVER QUOTE PANEL ===== -->
    <div id="slideQuoteOverlay" style="position: fixed; inset: 0; background: rgba(0,0,0,0.5); z-index: 999998; opacity: 0; pointer-events: none; transition: opacity 0.4s ease;"></div>
    
    <div id="slideQuotePanel" style="
        position: fixed; top: 0; right: 0; width: 100vw; height: 100vh; max-width: 1000px;
        background: #ffffff; z-index: 999999;
        transform: translateX(100%); transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
        display: flex; box-shadow: -10px 0 30px rgba(0,0,0,0.2);
    ">
        <!-- Left Side: Branding & Image (Hidden on Mobile) -->
        <div class="q-slide-left">
            <div class="q-slide-bg-img" style="background-image: url('https://images.unsplash.com/photo-1441974231531-c6227db76b6e?q=80&w=2560&auto=format&fit=crop');"></div>
            <div class="q-slide-overlay"></div>
            <div class="q-slide-content">
                <img src="favicon_white-removebg-preview.png" alt="OurFirstCode Logo" style="width: 180px; margin-bottom: 20px;">
                <h2 style="font-size: 2.2rem; font-weight: 800; color: #fff; margin: 0; line-height: 1.2;">Let's Build Something Extraordinary.</h2>
                <p style="color: #e2e8f0; font-size: 1rem; margin-top: 10px;">Transform your visionary concepts into high-performance digital reality.</p>
            </div>
        </div>

        <!-- Right Side: Form -->
        <div class="q-slide-right q-scroll-area">
            <button onclick="closeQuotePanel()" class="q-panel-close-btn">
                <i class="fas fa-times"></i>
            </button>
            
            <div style="margin-bottom: 24px;">
                <h2 style="margin: 0; font-size: 1.8rem; font-weight: 800; letter-spacing: -0.5px; color: #0f172a; font-family: 'Outfit', sans-serif;">Get a Quote</h2>
                <p style="color: #64748b; margin: 6px 0 0; font-size: 0.95rem;">Tell us about your project and we'll get back to you shortly.</p>
            </div>
            
            <form id="quoteForm" onsubmit="submitQuoteForm(event)">
                <div class="q-row-grid">
                    <div class="q-input-group">
                        <label>Full Name</label>
                        <input type="text" id="qName" required placeholder="John Doe">
                    </div>
                    <div class="q-input-group">
                        <label>Email Address</label>
                        <input type="email" id="qEmail" required placeholder="john@example.com">
                    </div>
                </div>

                <div class="q-row-grid">
                    <div class="q-input-group">
                        <label>Company Name</label>
                        <input type="text" id="qCompany" placeholder="Your Company Ltd">
                    </div>
                    <div class="q-input-group">
                        <label>Phone Number</label>
                        <input type="tel" id="qPhone" required placeholder="+91 00000 00000">
                    </div>
                </div>

                <div class="q-input-group">
                    <label>Service Needed</label>
                    <select id="qService" required>
                        <option value="">Select a service...</option>
                        <option value="Software, Web & App">Software, Web & App</option>
                        <option value="Internship & Training">Internship & Training</option>
                        <option value="Service & Maintenance">Service & Maintenance</option>
                        <option value="AI & Automation">AI & Automation</option>
                        <option value="Other">Other</option>
                    </select>
                </div>

                <div class="q-input-group">
                    <label>Expected Duration</label>
                    <div class="q-chip-group">
                        <button type="button" class="q-prof-chip" onclick="selectProfDuration(this, 'Urgent')">Urgent</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfDuration(this, '1 Month')">1M</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfDuration(this, '2-3 Months')">2-3M</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfDuration(this, 'Flexible')">Flexible</button>
                    </div>
                    <input type="hidden" id="qDuration" value="">
                </div>

                <div class="q-input-group">
                    <label>Project Requirements</label>
                    <textarea id="qMessage" required rows="2" placeholder="Briefly describe your goals..."></textarea>
                </div>

                <div class="q-input-group" style="margin-bottom: 24px;">
                    <label>Estimated Budget</label>
                    <div class="q-chip-group">
                        <button type="button" class="q-prof-chip" onclick="selectProfBudget(this, 'Flexible')">Custom</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfBudget(this, '< ₹25k')">< 25k</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfBudget(this, '₹25k - ₹50k')">25-50k</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfBudget(this, '₹50k - ₹1L')">50k-1L</button>
                        <button type="button" class="q-prof-chip" onclick="selectProfBudget(this, '₹1L+')">1L+</button>
                    </div>
                    <input type="hidden" id="qBudget" value="">
                </div>

                <button type="submit" id="quoteSubmitBtn" class="q-submit-btn">
                    Submit Request
                </button>

                <div id="quoteSuccess" style="display:none; margin-top:20px; text-align:center; padding:16px; background:#f0fdf4; border:1px solid #bcf0da; border-radius:12px; color:#166534; font-size:0.95rem; font-weight: 600;">
                    Thank you! Your request has been received.
                </div>
            </form>
        </div>
    </div>

    <style>
        .q-slide-left {
            flex: 1; position: relative; overflow: hidden; display: flex; align-items: flex-end; padding: 40px;
        }
        .q-slide-bg-img {
            position: absolute; inset: 0; background-size: cover; background-position: center; z-index: 1;
        }
        .q-slide-overlay {
            position: absolute; inset: 0; background: linear-gradient(to top, rgba(15,23,42,0.95) 0%, rgba(15,23,42,0.1) 100%); z-index: 2;
        }
        .q-slide-content {
            position: relative; z-index: 3; max-width: 400px;
        }
        
        .q-slide-right {
            width: 500px; background: #ffffff; padding: 40px; position: relative; overflow-y: auto; flex-shrink: 0;
        }

        .q-panel-close-btn {
            position: absolute; top: 20px; right: 20px;
            background: #f1f5f9; border: none; color: #64748b;
            width: 36px; height: 36px; border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            font-size: 16px; cursor: pointer; transition: all 0.2s ease; z-index: 10;
        }
        .q-panel-close-btn:hover {
            background: #e2e8f0; color: #0f172a; transform: rotate(90deg);
        }
        
        .q-row-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
        .q-input-group { margin-bottom: 16px; }
        .q-input-group label { display: block; color: #64748b; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif; }
        .q-input-group input, .q-input-group select, .q-input-group textarea {
            width: 100%; padding: 12px 16px; border-radius: 12px;
            background: #f8fafc; border: 1px solid #e2e8f0;
            color: #0f172a; font-size: 0.95rem; outline: none; transition: all 0.2s ease;
            font-family: 'Plus Jakarta Sans', sans-serif; box-sizing: border-box;
        }
        .q-input-group textarea { resize: vertical; min-height: 60px; }
        .q-input-group input:focus, .q-input-group select:focus, .q-input-group textarea:focus {
            background: #ffffff; border-color: #6366f1; box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1);
        }
        
        .q-chip-group { display: flex; flex-wrap: wrap; gap: 6px; }
        .q-prof-chip {
            padding: 8px 14px; border-radius: 8px; border: 1px solid #e2e8f0; background: #ffffff;
            color: #475569; font-size: 0.85rem; font-weight: 600; cursor: pointer; transition: all 0.2s ease;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        .q-prof-chip:hover { border-color: #cbd5e1; background: #f8fafc; color: #0f172a; }
        .q-prof-chip.selected {
            background: #0f172a !important; border-color: #0f172a !important; color: #ffffff !important;
            box-shadow: 0 4px 10px rgba(15, 23, 42, 0.2);
        }
        
        .q-submit-btn {
            width: 100%; padding: 16px; border: none; border-radius: 14px;
            background: linear-gradient(135deg, #4f46e5, #0ea5e9); color: #fff; font-size: 1.05rem;
            font-weight: 700; letter-spacing: 0.5px; cursor: pointer; transition: all 0.3s ease;
            box-shadow: 0 10px 20px -5px rgba(79, 70, 229, 0.4); font-family: 'Outfit', sans-serif;
        }
        .q-submit-btn:hover { transform: translateY(-2px); box-shadow: 0 15px 25px -5px rgba(79, 70, 229, 0.5); }
        
        .q-scroll-area::-webkit-scrollbar { width: 6px; }
        .q-scroll-area::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 10px; }
        
        @media screen and (max-width: 900px) {
            .q-slide-left { display: none; }
            .q-slide-right { width: 100vw; padding: 30px 20px; }
        }
        @media screen and (max-width: 500px) {
            .q-row-grid { grid-template-columns: 1fr; gap: 0; }
            .q-input-group { margin-bottom: 12px; }
        }
    </style>

    <script>
        function openQuotePanel() {
            document.getElementById('slideQuoteOverlay').style.pointerEvents = 'auto';
            document.getElementById('slideQuoteOverlay').style.opacity = '1';
            document.getElementById('slideQuotePanel').style.transform = 'translateX(0)';
            document.body.style.overflow = 'hidden';
        }

        function closeQuotePanel() {
            document.getElementById('slideQuoteOverlay').style.opacity = '0';
            document.getElementById('slideQuoteOverlay').style.pointerEvents = 'none';
            document.getElementById('slideQuotePanel').style.transform = 'translateX(100%)';
            document.body.style.overflow = '';
            setTimeout(() => {
                const form = document.getElementById('quoteForm');
                if(form) form.reset();
                const success = document.getElementById('quoteSuccess');
                if(success) success.style.display = 'none';
                const btn = document.getElementById('quoteSubmitBtn');
                if(btn) btn.style.display = 'block';
                document.querySelectorAll('.q-prof-chip').forEach(el => el.classList.remove('selected'));
            }, 400);
        }

        document.getElementById('slideQuoteOverlay').addEventListener('click', closeQuotePanel);

        function selectProfBudget(el, val) {
            el.parentElement.querySelectorAll('.q-prof-chip').forEach(c => c.classList.remove('selected'));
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
                source: 'Slide-Over Panel'
            };

            const WEBHOOK_URL = "https://discord.com/api/webhooks/1314986799047151666/eQn0DqZpXyQkL-sL88V50DCLpQc9_tA0B59QpD_D__M4tT6N8Q1Z4RkZ6QhL6QhL6QhL";
            
            const discordPayload = {
                content: "🚀 **New Quote Request (Slide-Over Panel)!**",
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
                    btn.style.display = 'none';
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

# Modify index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Revert buttons back to calling a function
index_html = index_html.replace('onclick="window.location.href=\'quote.html\'"', 'onclick="openQuotePanel()"')
index_html = index_html.replace('href="quote.html"', 'onclick="openQuotePanel()"')

# Insert the slide panel right before </body>
index_html = index_html.replace('</body>', slide_panel_code + '\n</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)
print("Updated index.html")

# Modify other HTML files
html_files = [f for f in os.listdir('.') if f.endswith('.html') and f not in ('quote.html', 'index.html')]
for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modified = False
    
    if 'onclick="window.location.href=\'quote.html\'"' in content:
        content = content.replace('onclick="window.location.href=\'quote.html\'"', 'onclick="openQuotePanel()"')
        modified = True
    
    if modified:
        # Also inject the panel code so it works on other pages too
        if '</body>' in content and 'id="slideQuotePanel"' not in content:
            content = content.replace('</body>', slide_panel_code + '\n</body>')
        
        with open(hf, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {hf}")

# Delete quote.html
if os.path.exists('quote.html'):
    os.remove('quote.html')
    print("Deleted quote.html")
