import re

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

start_marker = '<form id="quoteForm" onsubmit="submitQuoteForm(event)">'
end_marker = '<div style="display: flex; gap: 12px; align-items: flex-start; margin-bottom: 30px;">'

new_form_content = """<form id="quoteForm" onsubmit="submitQuoteForm(event)">
                    <!-- Row 1: Name & Last Name -->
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

                    <!-- Row 2: Email & Phone -->
                    <div class="q-row-grid">
                        <div class="q-input-group">
                            <label>Work email address <span style="color:#ef4444">*</span></label>
                            <input type="email" id="qEmail" required placeholder="john@company.com">
                        </div>
                        <div class="q-input-group">
                            <label>Phone Number</label>
                            <input type="tel" id="qPhone" required placeholder="+91 00000 00000">
                        </div>
                    </div>

                    <!-- Next: Company Name (Full Width) -->
                    <div class="q-input-group">
                        <label>Company Name</label>
                        <input type="text" id="qCompany" placeholder="Your Company Ltd">
                    </div>

                    <!-- Next: Details about service (Full Width) -->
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

                    <!-- Next: Budget (Full Width) -->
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

                    """

start_idx = index_html.find(start_marker)
if start_idx != -1:
    end_idx = index_html.find(end_marker, start_idx)
    updated_html = index_html[:start_idx] + new_form_content + index_html[end_idx:]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(updated_html)
    print("Successfully reverted and formatted the form")
else:
    print("Could not find start marker")
