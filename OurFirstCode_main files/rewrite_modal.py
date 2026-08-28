import sys

with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find start and end indices
start_idx = -1
end_idx = -1
for i, line in enumerate(lines):
    if "<!-- ===== GET A QUOTE MODAL (Professional) =====" in line:
        start_idx = i
    if "function closeQuoteModal() {" in line and start_idx != -1:
        # The end of closeQuoteModal is 7 lines down
        end_idx = i + 8
        break

if start_idx == -1 or end_idx == -1:
    print("Could not find modal bounds")
    sys.exit(1)

new_modal = """    <!-- ===== GET A QUOTE MODAL (Premium) ===== -->
    <div id="quoteModal" style="
        background: rgba(15, 23, 42, 0.6);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        display: none; position: fixed; inset: 0; z-index: 99999;
        align-items: center; justify-content: center;
        padding: 20px;
        opacity: 0; transition: opacity 0.3s ease;
    ">
        <div style="
            background: #ffffff;
            border-radius: 24px; width: 100%; max-width: 480px;
            max-height: 90vh; 
            padding: 32px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25), 0 0 0 1px rgba(0,0,0,0.05);
            position: relative;
            color: #0f172a;
            font-family: 'Plus Jakarta Sans', sans-serif;
            display: flex;
            flex-direction: column;
            transform: scale(0.95); transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        " id="quoteModalContent">
            
            <!-- Close Button -->
            <button type="button" onclick="closeQuoteModal()" class="q-close-btn">
                <i class="fas fa-times"></i>
            </button>

            <div style="margin-bottom: 24px;">
                <h2 style="margin: 0; font-size: 1.8rem; font-weight: 800; letter-spacing: -0.5px; color: #0f172a; font-family: 'Outfit', sans-serif;">Get a Quote</h2>
                <p style="color: #64748b; margin: 6px 0 0; font-size: 0.95rem;">Tell us about your project and we'll get back to you shortly.</p>
            </div>

            <div style="overflow-y: auto; padding-right: 8px; flex-grow: 1;" class="q-scroll-area">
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
                            <button type="button" class="q-prof-chip" onclick="selectProfDuration(this, 'Urgent (1-2 weeks)')">Urgent</button>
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
    </div>

    <style>
        .q-close-btn {
            position: absolute; top: 20px; right: 20px;
            background: #f1f5f9; border: none; color: #64748b;
            width: 36px; height: 36px; border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            font-size: 16px; cursor: pointer; transition: all 0.2s ease;
        }
        .q-close-btn:hover {
            background: #e2e8f0; color: #0f172a; transform: rotate(90deg);
        }
        
        .q-row-grid {
            display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px;
        }
        
        .q-input-group {
            margin-bottom: 16px;
        }
        
        .q-input-group label {
            display: block; color: #64748b; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px; font-weight: 700; font-family: 'Plus Jakarta Sans', sans-serif;
        }
        
        .q-input-group input, .q-input-group select, .q-input-group textarea {
            width: 100%; padding: 12px 16px; border-radius: 12px;
            background: #f8fafc; border: 1px solid #e2e8f0;
            color: #0f172a; font-size: 0.95rem; outline: none; transition: all 0.2s ease;
            font-family: 'Plus Jakarta Sans', sans-serif;
            box-sizing: border-box;
        }
        
        .q-input-group textarea {
            resize: vertical; min-height: 60px;
        }
        
        .q-input-group input:focus, .q-input-group select:focus, .q-input-group textarea:focus {
            background: #ffffff; border-color: #6366f1;
            box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1);
        }
        
        .q-chip-group {
            display: flex; flex-wrap: wrap; gap: 6px;
        }
        
        .q-prof-chip {
            padding: 8px 14px; border-radius: 8px;
            border: 1px solid #e2e8f0; background: #ffffff;
            color: #475569; font-size: 0.85rem; font-weight: 600;
            cursor: pointer; transition: all 0.2s ease;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        
        .q-prof-chip:hover {
            border-color: #cbd5e1; background: #f8fafc; color: #0f172a;
        }
        
        .q-prof-chip.selected {
            background: #0f172a !important; border-color: #0f172a !important;
            color: #ffffff !important; box-shadow: 0 4px 10px rgba(15, 23, 42, 0.2);
        }
        
        .q-submit-btn {
            width: 100%; padding: 16px; border: none; border-radius: 14px;
            background: linear-gradient(135deg, #4f46e5, #0ea5e9);
            color: #fff; font-size: 1.05rem; font-weight: 700; letter-spacing: 0.5px;
            cursor: pointer; transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            box-shadow: 0 10px 20px -5px rgba(79, 70, 229, 0.4);
            font-family: 'Outfit', sans-serif;
        }
        
        .q-submit-btn:hover {
            transform: translateY(-2px); box-shadow: 0 15px 25px -5px rgba(79, 70, 229, 0.5);
        }
        
        .q-submit-btn:active {
            transform: translateY(0);
        }

        .q-scroll-area::-webkit-scrollbar { width: 6px; }
        .q-scroll-area::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 10px; }
        .q-scroll-area::-webkit-scrollbar-track { background: transparent; }

        @media screen and (max-width: 500px) {
            .q-row-grid { grid-template-columns: 1fr; gap: 0; }
            .q-input-group { margin-bottom: 12px; }
            #quoteModalContent { padding: 24px !important; max-height: 85vh; }
        }
    </style>

    <script>
        function openQuoteModal() {
            const modal = document.getElementById('quoteModal');
            document.body.style.overflow = 'hidden';
            modal.style.display = 'flex';
            setTimeout(() => {
                modal.style.opacity = '1';
                document.getElementById('quoteModalContent').style.transform = 'scale(1)';
            }, 10);
        }

        function closeQuoteModal() {
            const modal = document.getElementById('quoteModal');
            modal.style.opacity = '0';
            document.getElementById('quoteModalContent').style.transform = 'scale(0.95)';
            setTimeout(() => {
                modal.style.display = 'none';
                document.body.style.overflow = '';
                document.getElementById('quoteForm').reset();
                document.getElementById('quoteSuccess').style.display = 'none';
                document.getElementById('quoteSubmitBtn').style.display = 'block';
                document.querySelectorAll('.q-prof-chip').forEach(el => el.classList.remove('selected'));
            }, 300);
        }
"""

lines[start_idx:end_idx] = [new_modal + '\n']

with open('index.html', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("Updated modal successfully.")
