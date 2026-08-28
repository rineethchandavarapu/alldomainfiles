import os
import re

# We will just rewrite the panel entirely in python to ensure it perfectly integrates the new step indicator and JS logic.
# Then inject it into all files.

slide_panel_code = """
    <!-- ===== SLIDE-OVER QUOTE PANEL ===== -->
    <div id="slideQuoteOverlay" style="position: fixed; inset: 0; background: rgba(0,0,0,0.5); z-index: 999998; opacity: 0; pointer-events: none; transition: opacity 0.4s ease;"></div>
    
    <div id="slideQuotePanel" style="
        position: fixed; top: 0; right: 0; width: 100vw; height: 100vh;
        background: #ffffff; z-index: 999999;
        transform: translateX(100%); transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
        display: flex;
    ">
        <!-- Left Side: Branding & Image Card (Hidden on Mobile) -->
        <div class="q-slide-left-container">
            <div class="q-slide-left">
                <div class="q-slide-bg-img" style="background-image: url('https://images.unsplash.com/photo-1441974231531-c6227db76b6e?q=80&w=2560&auto=format&fit=crop');"></div>
                <div class="q-slide-overlay"></div>
                
                <div class="q-slide-content-top" style="position: relative; z-index: 3;">
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <img src="favicon_white-removebg-preview.png" alt="OurFirstCode Logo" style="width: 32px; height: 32px;">
                        <span style="color: #fff; font-size: 1.2rem; font-weight: 700; font-family: 'Outfit', sans-serif;">OurFirstCode</span>
                    </div>
                </div>

                <div class="q-slide-content" style="position: relative; z-index: 3; max-width: 480px; margin-top: auto; margin-bottom: auto;">
                    <h2 style="font-size: 3.5rem; font-weight: 400; color: #fff; margin: 0 0 30px; line-height: 1.1; font-family: 'Playfair Display', serif;">Digital & AI that <br><i style="font-style: italic;">scales with you</i></h2>
                    
                    <div style="display: flex; flex-direction: column; gap: 16px; margin-bottom: 40px;">
                        <div style="display: flex; align-items: center; gap: 12px; color: #e2e8f0; font-size: 1.1rem; font-weight: 500;">
                            <i class="fas fa-magic" style="color: #f97316;"></i> Custom Software & Apps.
                        </div>
                        <div style="display: flex; align-items: center; gap: 12px; color: #e2e8f0; font-size: 1.1rem; font-weight: 500;">
                            <i class="fas fa-calendar-check" style="color: #f97316;"></i> Delivered in weeks, not months.
                        </div>
                        <div style="display: flex; align-items: center; gap: 12px; color: #e2e8f0; font-size: 1.1rem; font-weight: 500;">
                            <i class="fas fa-robot" style="color: #f97316;"></i> Intelligent AI Automation.
                        </div>
                    </div>

                    <!-- Testimonial/Trust Card -->
                    <div style="background: rgba(255,255,255,0.95); padding: 24px; border-radius: 16px; box-shadow: 0 10px 30px rgba(0,0,0,0.1);">
                        <p style="color: #334155; font-size: 0.95rem; line-height: 1.5; font-weight: 500; margin: 0 0 16px;">
                            <i class="fas fa-quote-left" style="color: #f97316; margin-right: 8px;"></i>
                            Partnerships like this are critical to delivering <strong>better outcomes on a global scale.</strong>
                        </p>
                        <div style="display: flex; align-items: center; gap: 12px;">
                            <img src="favicon.ico" alt="Avatar" style="width: 40px; height: 40px; border-radius: 50%; object-fit: cover; background: #0f172a; padding: 4px;">
                            <div>
                                <div style="color: #0f172a; font-weight: 700; font-size: 0.9rem;">Gundebommu Lakkshmi Vinayack</div>
                                <div style="color: #64748b; font-size: 0.8rem;">COO, OurFirstCode</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Right Side: Form -->
        <div class="q-slide-right q-scroll-area">
            <button onclick="closeQuotePanel()" class="q-panel-close-btn">
                <i class="fas fa-times"></i>
            </button>
            
            <div style="max-width: 480px; width: 100%; margin: 0 auto; padding-top: 80px;">
                <div style="margin-bottom: 36px;">
                    <div id="qStepIndicator" style="display: inline-block; font-size: 0.75rem; font-weight: 700; color: #f97316; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 16px; background: #fff7ed; padding: 6px 14px; border-radius: 20px; font-family: 'Plus Jakarta Sans', sans-serif;">Step 1 of 2</div>
                    <h2 style="margin: 0; font-size: 2.8rem; font-weight: 600; color: #0f172a; font-family: 'Playfair Display', serif; letter-spacing: -0.5px;">Request a quote</h2>
                    <p style="color: #64748b; margin: 8px 0 0; font-size: 1rem;">Get started by connecting with our team</p>
                </div>
                
                <form id="quoteForm" onsubmit="submitQuoteForm(event)">
                    
                    <!-- STEP 1 -->
                    <div id="qStep1">
                        <div class="q-row-grid">
                            <div class="q-input-group">
                                <label>First Name <span style="color:#ef4444">*</span></label>
                                <input type="text" id="qName" required placeholder="John">
                            </div>
                            <div class="q-input-group">
                                <label>Last Name</label>
                                <input type="text" id="qLastName" placeholder="Doe">
                            </div>
                        </div>

                        <div class="q-row-grid">
                            <div class="q-input-group">
                                <label>Email <span style="color:#ef4444">*</span></label>
                                <input type="email" id="qEmail" required placeholder="john@company.com">
                            </div>
                            <div class="q-input-group">
                                <label>Phone Number</label>
                                <input type="tel" id="qPhone" required placeholder="+91 00000 00000">
                            </div>
                        </div>

                        <div class="q-input-group">
                            <label>Organization or Company Name</label>
                            <input type="text" id="qCompany" placeholder="Your Company Ltd">
                        </div>

                        <button type="button" class="q-submit-btn-new" onclick="nextQuoteStep()">
                            Next Step <i class="fas fa-arrow-right" style="margin-left: 8px;"></i>
                        </button>
                    </div>

                    <!-- STEP 2 -->
                    <div id="qStep2" style="display: none;">
                        <button type="button" onclick="prevQuoteStep()" style="background:none; border:none; color:#64748b; font-size:0.95rem; font-weight:500; font-family: 'Plus Jakarta Sans', sans-serif; cursor:pointer; margin-bottom:20px; padding:0; display:flex; align-items:center; gap:6px; transition: color 0.2s ease;">
                            <i class="fas fa-arrow-left"></i> Back
                        </button>

                        <div class="q-input-group">
                            <label>Service Needed <span style="color:#ef4444">*</span></label>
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

                        <div style="display: flex; gap: 12px; align-items: flex-start; margin-bottom: 30px;">
                            <input type="checkbox" id="qAgree" required style="margin-top: 4px; accent-color: #f97316; width: 16px; height: 16px;">
                            <label for="qAgree" style="color: #475569; font-size: 0.85rem; line-height: 1.5; font-family: 'Plus Jakarta Sans', sans-serif;">
                                By completing this form, I agree to receive communications from OurFirstCode. I can unsubscribe at any time. For more information, please review our <a href="privacy.html" style="color: #64748b; text-decoration: underline;">Privacy Policy</a>.
                            </label>
                        </div>

                        <button type="submit" id="quoteSubmitBtn" class="q-submit-btn-new">
                            Submit Request
                        </button>
                    </div>

                    <div id="quoteSuccess" style="display:none; margin-top:20px; text-align:center; padding:16px; background:#f0fdf4; border:1px solid #bcf0da; border-radius:12px; color:#166534; font-size:0.95rem; font-weight: 600;">
                        Thank you! Your request has been received.
                    </div>
                </form>
            </div>
        </div>
    </div>

    <style>
        .q-slide-left-container {
            flex: 1; padding: 24px; display: flex; flex-direction: column; background: #ffffff;
        }
        
        .q-slide-left {
            flex: 1; position: relative; overflow: hidden; display: flex; flex-direction: column; padding: 40px;
            border-radius: 24px;
        }
        .q-slide-bg-img {
            position: absolute; inset: 0; background-size: cover; background-position: center; z-index: 1;
        }
        .q-slide-overlay {
            position: absolute; inset: 0; background: linear-gradient(135deg, rgba(15,23,42,0.6) 0%, rgba(15,23,42,0.8) 100%); z-index: 2;
        }
        
        .q-slide-right {
            width: 50%; background: #ffffff; padding: 0 40px 40px; position: relative; overflow-y: auto; flex-shrink: 0; display: flex; flex-direction: column;
        }

        .q-panel-close-btn {
            position: absolute; top: 20px; right: 20px;
            background: transparent; border: none; color: #64748b;
            width: 36px; height: 36px;
            display: flex; align-items: center; justify-content: center;
            font-size: 20px; cursor: pointer; transition: all 0.2s ease; z-index: 10;
        }
        .q-panel-close-btn:hover {
            color: #0f172a; transform: scale(1.1);
        }
        
        .q-row-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
        .q-input-group { margin-bottom: 20px; }
        .q-input-group label { display: block; color: #475569; font-size: 0.85rem; margin-bottom: 8px; font-weight: 500; font-family: 'Plus Jakarta Sans', sans-serif; }
        .q-input-group input, .q-input-group select, .q-input-group textarea {
            width: 100%; padding: 12px 16px; border-radius: 8px;
            background: #ffffff; border: 1px solid #e2e8f0;
            color: #0f172a; font-size: 0.95rem; outline: none; transition: all 0.2s ease;
            font-family: 'Plus Jakarta Sans', sans-serif; box-sizing: border-box;
        }
        .q-input-group textarea { resize: vertical; min-height: 80px; }
        .q-input-group input:focus, .q-input-group select:focus, .q-input-group textarea:focus {
            border-color: #0f172a; box-shadow: 0 0 0 1px #0f172a;
        }
        
        .q-chip-group { display: flex; flex-wrap: wrap; gap: 6px; }
        .q-prof-chip {
            padding: 8px 14px; border-radius: 20px; border: 1px solid #e2e8f0; background: #ffffff;
            color: #475569; font-size: 0.85rem; font-weight: 500; cursor: pointer; transition: all 0.2s ease;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        .q-prof-chip:hover { border-color: #94a3b8; }
        .q-prof-chip.selected {
            background: #f97316 !important; border-color: #f97316 !important; color: #ffffff !important;
        }
        
        .q-submit-btn-new {
            width: 100%; padding: 16px; border: none; border-radius: 30px;
            background: #000000; color: #fff; font-size: 1rem;
            font-weight: 600; cursor: pointer; transition: all 0.3s ease;
            font-family: 'Plus Jakarta Sans', sans-serif; margin-top: 10px;
        }
        .q-submit-btn-new:hover { background: #1e293b; transform: translateY(-2px); box-shadow: 0 10px 20px rgba(0,0,0,0.1); }
        
        .q-scroll-area::-webkit-scrollbar { width: 6px; }
        .q-scroll-area::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 10px; }
        
        @media screen and (max-width: 1000px) {
            .q-slide-left-container { display: none; }
            .q-slide-right { width: 100vw; padding: 20px; }
        }
        @media screen and (max-width: 500px) {
            .q-row-grid { grid-template-columns: 1fr; gap: 0; }
            .q-input-group { margin-bottom: 16px; }
        }
    </style>

    <script>
        function openQuotePanel() {
            document.getElementById('slideQuoteOverlay').style.pointerEvents = 'auto';
            document.getElementById('slideQuoteOverlay').style.opacity = '1';
            document.getElementById('slideQuotePanel').style.transform = 'translateX(0)';
            document.body.style.overflow = 'hidden';
            // Reset to step 1
            document.getElementById('qStep1').style.display = 'block';
            document.getElementById('qStep2').style.display = 'none';
            document.getElementById('qStepIndicator').innerText = 'Step 1 of 2';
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
                if(btn) { btn.style.display = 'block'; btn.disabled = false; btn.textContent = 'Submit Request'; }
                document.querySelectorAll('.q-prof-chip').forEach(el => el.classList.remove('selected'));
                document.getElementById('qStep1').style.display = 'block';
                document.getElementById('qStep2').style.display = 'none';
                document.getElementById('qStepIndicator').innerText = 'Step 1 of 2';
            }, 400);
        }
        
        function nextQuoteStep() {
            // Basic validation
            const name = document.getElementById('qName').value.trim();
            const email = document.getElementById('qEmail').value.trim();
            
            if(!name || !email) {
                alert("Please fill in your First Name and Email before proceeding.");
                return;
            }
            
            // Proceed to next step
            document.getElementById('qStep1').style.display = 'none';
            document.getElementById('qStep2').style.display = 'block';
            document.getElementById('qStepIndicator').innerText = 'Step 2 of 2';
        }
        
        function prevQuoteStep() {
            document.getElementById('qStep2').style.display = 'none';
            document.getElementById('qStep1').style.display = 'block';
            document.getElementById('qStepIndicator').innerText = 'Step 1 of 2';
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

            const name = document.getElementById('qName').value;
            const lastName = document.getElementById('qLastName') ? document.getElementById('qLastName').value : '';
            const fullName = lastName ? `${name} ${lastName}` : name;

            const data = {
                name: fullName,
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

# Inject into all files
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html') and file != 'quote.html':
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception:
                continue
                
            p_start = content.find('<!-- ===== SLIDE-OVER QUOTE PANEL ===== -->')
            if p_start != -1:
                p_end = content.find('</script>', p_start) + len('</script>')
                content = content[:p_start] + slide_panel_code + content[p_end:]
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {filepath}")
