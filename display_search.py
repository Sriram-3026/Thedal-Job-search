"""
Display Search UI Module
Returns HTML strings for use with Flask's render_template_string.
"""


def get_search_form_html():
    """Return the HTML for the job search form page."""
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Thedal — Find Your Dream Job</title>
    <meta name="description" content="Smart job search portal. Search across LinkedIn, Indeed, Naukri, and more with resume skill matching.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        *, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }

        :root {
            --primary: #e62429;
            --primary-dark: #b31b20;
            --secondary: #6cb4ee;
            --accent: #0047b3;
            --bg: #090c15;
            --surface: #12182b;
            --surface2: #1c2541;
            --border: rgba(230, 36, 41, 0.25);
            --text: #f0f4f8;
            --text-muted: #8f9bb3;
            --radius: 14px;
            --shadow: 0 8px 40px rgba(230, 36, 41, 0.18);
        }

        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 24px;
            color: var(--text);
        }

        /* Animated background blobs */
        body::before, body::after {
            content: '';
            position: fixed;
            border-radius: 50%;
            filter: blur(80px);
            opacity: 0.15;
            pointer-events: none;
        }
        body::before {
            width: 500px; height: 500px;
            background: var(--primary);
            top: -100px; left: -100px;
            animation: float1 8s ease-in-out infinite;
        }
        body::after {
            width: 400px; height: 400px;
            background: var(--accent);
            bottom: -80px; right: -80px;
            animation: float2 10s ease-in-out infinite;
        }
        @keyframes float1 { 0%,100%{transform:translate(0,0)} 50%{transform:translate(40px,30px)} }
        @keyframes float2 { 0%,100%{transform:translate(0,0)} 50%{transform:translate(-30px,-40px)} }

        .card {
            position: relative;
            width: 100%;
            max-width: 750px;
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 24px;
            box-shadow: var(--shadow);
            overflow: hidden;
            animation: fadeUp 0.5s ease both;
        }
        @keyframes fadeUp { from{opacity:0;transform:translateY(24px)} to{opacity:1;transform:translateY(0)} }

        .card-header {
            background: linear-gradient(135deg, var(--primary) 0%, #c01e23 50%, var(--accent) 100%);
            padding: 44px 36px 36px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        .card-header::after {
            content: '';
            position: absolute;
            inset: 0;
            background: url("data:image/svg+xml,%3Csvg width='40' height='40' viewBox='0 0 40 40' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23fff' fill-opacity='0.05'%3E%3Ccircle cx='20' cy='20' r='2'/%3E%3C/g%3E%3C/svg%3E");
        }
        .card-header h1 {
            font-size: 2rem;
            font-weight: 800;
            color: #fff;
            letter-spacing: -0.5px;
            position: relative;
        }
        .card-header p {
            margin-top: 8px;
            color: rgba(255,255,255,0.82);
            font-size: 0.95rem;
            position: relative;
        }


        .card-body {
            padding: 36px;
        }

        .form-group {
            margin-bottom: 22px;
        }
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--secondary);
            letter-spacing: 0.3px;
            text-transform: uppercase;
        }
        .input-wrapper {
            position: relative;
        }

        input[type="text"], input[type="file"], select {
            width: 100%;
            background: var(--surface2);
            border: 1.5px solid var(--border);
            border-radius: var(--radius);
            color: var(--text);
            font-family: 'Inter', sans-serif;
            font-size: 0.97rem;
            padding: 13px 14px;
            transition: border-color 0.25s, box-shadow 0.25s;
            outline: none;
        }
        input[type="file"] { padding-left: 14px; cursor: pointer; }
        input[type="text"]::placeholder { color: var(--text-muted); }
        input[type="text"]:focus, input[type="file"]:focus, select:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(108,99,255,0.2);
        }
        input[type="file"]::file-selector-button {
            background: var(--primary);
            color: #fff;
            border: none;
            border-radius: 8px;
            padding: 7px 14px;
            font-weight: 600;
            font-size: 0.85rem;
            cursor: pointer;
            margin-right: 10px;
            transition: background 0.2s;
        }
        input[type="file"]::file-selector-button:hover { background: var(--primary-dark); }
        /* Select styling */
        .select-wrapper { position: relative; }
        .select-wrapper select {
            appearance: none;
            -webkit-appearance: none;
            cursor: pointer;
            padding-right: 36px;
        }
        .select-wrapper select option { background: var(--surface2); color: var(--text); }
        .select-arrow {
            position: absolute;
            right: 14px;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
            font-size: 0.85rem;
            pointer-events: none;
        }

        /* Suggestions dropdown */
        .suggestions-list {
            display: none;
            position: absolute;
            top: calc(100% + 4px);
            left: 0; right: 0;
            background: var(--surface2);
            border: 1.5px solid var(--border);
            border-radius: var(--radius);
            max-height: 200px;
            overflow-y: auto;
            z-index: 100;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3);
        }
        .suggestions-list.active { display: block; }
        .suggestion-item {
            padding: 11px 14px;
            cursor: pointer;
            font-size: 0.92rem;
            border-bottom: 1px solid rgba(255,255,255,0.04);
            transition: background 0.15s;
        }
        .suggestion-item:last-child { border-bottom: none; }
        .suggestion-item:hover, .suggestion-item.selected {
            background: rgba(108,99,255,0.18);
            color: var(--secondary);
        }

        .hint {
            margin-top: 6px;
            font-size: 0.78rem;
            color: var(--text-muted);
        }

        .file-status {
            margin-top: 8px;
            font-size: 0.82rem;
            color: var(--text-muted);
            min-height: 18px;
        }

        .btn-search {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #e63946 0%, #457b9d 100%);
            color: #fff;
            text-decoration: none;
            border-radius: var(--radius);
            font-family: 'Inter', sans-serif;
            font-size: 1rem;
            font-weight: 700;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s, opacity 0.2s;
            margin-top: 6px;
            letter-spacing: 0.3px;
        }
        .btn-search:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 28px rgba(108,99,255,0.4);
        }
        .btn-search:active { transform: translateY(0); }
        .btn-search:disabled { opacity: 0.55; cursor: not-allowed; transform: none; }

        /* Loading overlay */
        #loading {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(15,12,26,0.85);
            backdrop-filter: blur(6px);
            z-index: 999;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 20px;
            animation: fadeIn 0.3s ease;
        }
        #loading.show { display: flex; }
        @keyframes fadeIn { from{opacity:0} to{opacity:1} }
        .spinner {
            width: 54px; height: 54px;
            border: 4px solid rgba(108,99,255,0.2);
            border-top-color: var(--primary);
            border-radius: 50%;
            animation: spin 0.9s linear infinite;
        }
        @keyframes spin { to { transform: rotate(360deg); } }
        .loading-text { color: var(--text); font-weight: 600; font-size: 1.05rem; }
        .loading-sub { color: var(--text-muted); font-size: 0.88rem; }

        .divider {
            border: none;
            border-top: 1px solid var(--border);
            margin: 6px 0 22px;
        }

        .portals {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            justify-content: center;
            padding: 18px 36px 24px;
        }
        .portal-badge {
            background: var(--surface2);
            border: 1px solid var(--border);
            border-radius: 20px;
            padding: 5px 13px;
            font-size: 0.78rem;
            color: var(--text-muted);
        }
    </style>
</head>
<body>
    <div id="loading" role="status" aria-live="polite">
        <div class="spinner"></div>
        <p class="loading-text">🔍 Searching across all portals...</p>
        <p class="loading-sub">This may take a few seconds</p>
    </div>

    <div class="card">
        <div class="card-header">
            <h1 style="color: #f5a623; font-family: 'Times New Roman', serif; text-transform: uppercase; letter-spacing: 2px; font-weight: 800; font-size: 2.5rem;">THEDAL</h1>
            <p>Free & Easy Job Search for Everyone</p>
            <div style="margin-top: 15px; padding: 10px 15px; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; font-size: 0.85rem; color: #f0f4f8; text-align: left; display: inline-block;">
                ⏳ <i>Note: For first-time users, the website may take up to 50 seconds to wake up. Please wait for a few seconds!</i>
            </div>
        </div>

        <form class="card-body" id="searchForm" action="/search" method="POST" enctype="multipart/form-data" onsubmit="return startSearch()">
            <div class="form-group">
                <label for="jobtitle">Job Title / Role</label>
                <div class="input-wrapper">
                    <input
                        type="text" id="jobtitle" name="jobtitle"
                        placeholder="e.g. Data Analyst, Software Engineer"
                        required autocomplete="off"
                        oninput="showSuggestions('job')"
                        onkeydown="handleKeyNav(event,'job')"
                    >
                    <div class="suggestions-list" id="jobSuggestions"></div>
                </div>
                <p class="hint">↑↓ to navigate, Enter to select</p>
            </div>

            <div class="form-group">
                <label for="location">Location</label>
                <div class="input-wrapper">
                    <input
                        type="text" id="location" name="location"
                        placeholder="e.g. Chennai, Bangalore, Remote"
                        required autocomplete="off"
                        oninput="showSuggestions('location')"
                        onkeydown="handleKeyNav(event,'location')"
                    >
                    <div class="suggestions-list" id="locationSuggestions"></div>
                </div>
                <p class="hint">↑↓ to navigate, Enter to select</p>
            </div>

            <div class="form-group">
                <label for="experience">Experience Level</label>
                <div class="input-wrapper select-wrapper">
                    <select id="experience" name="experience">
                        <option value="any">Any Experience</option>
                        <option value="fresher">Fresher (0–1 year)</option>
                        <option value="junior">Junior (1–3 years)</option>
                        <option value="mid">Mid-Level (3–5 years)</option>
                        <option value="senior">Senior (5+ years)</option>
                    </select>
                    <span class="select-arrow">▾</span>
                </div>
            </div>

            <hr class="divider">

            <div class="form-group">
                <label for="resume">Resume (Optional)</label>
                <input type="file" id="resume" name="resume" accept=".txt,.pdf,.docx,.doc" onchange="onFileChange(event)">
                <p class="file-status" id="fileStatus">Supported: PDF, DOCX, TXT — auto-matches your skills</p>
            </div>

            <button type="submit" class="btn-search" id="searchBtn">🚀 Search Jobs</button>
        </form>

        <div class="portals">
            <span class="portal-badge">🔗 LinkedIn</span>
            <span class="portal-badge">💼 Indeed</span>
            <span class="portal-badge">💼 Naukri</span>
            <span class="portal-badge">🎓 Internshala</span>
            <span class="portal-badge">👹 Monster</span>
            <span class="portal-badge">🔍 Google Jobs</span>
        </div>
    </div>

    <script>
        const JOB_ROLES = [
            // Tech & IT Roles
            "Data Analyst","Software Engineer","junior Python Developer","Python Developer","AI/ML Engineer",
            "Junior Data Analyst","Junior Data Engineer","Junior Data Scientist","Java Developer",
            "Frontend Developer","Backend Developer","Full Stack Developer","DevOps Engineer",
            "Machine Learning Engineer","Data Scientist","Business Analyst","Product Manager",
            "UI/UX Designer","Database Administrator","System Administrator","QA Engineer",
            "Mobile Developer","Cloud Engineer","Security Engineer","Network Engineer",
            "React Developer","Angular Developer","Node.js Developer","Data Engineer",
            "AI Engineer","Cybersecurity Analyst","ERP Consultant","SAP Consultant",
            "Site Reliability Engineer (SRE)", "Blockchain Developer", "Data Architect", 
            "Embedded Systems Engineer", "Game Developer", "Automation Tester", 
            "Information Security Analyst", "IT Manager", "Technical Support Engineer",
            "Systems Analyst", "Big Data Engineer", "Scrum Master", "Salesforce Developer",

            // Management & Operations
            "Operations Manager", "Project Manager", "Business Operations Analyst", "General Manager", 
            "Office Administrator", "Facility Manager", "Logistics Coordinator", "Supply Chain Analyst", 
            "Procurement Specialist", "Inventory Manager", "Executive Assistant", "Store Manager",

            // Marketing, Content & Creative
            "Digital Marketer", "Social Media Manager", "Content Writer", "Copywriter", 
            "SEO Specialist", "Brand Manager", "Public Relations Specialist", "Marketing Executive", 
            "Graphic Designer", "Video Editor", "Event Planner", "UI/UX Researcher", "Creative Director", "Media Buyer",

            // Sales & Business Development
            "Business Development Executive", "Inside Sales Specialist", "Account Manager", "Sales Manager", 
            "Retail Sales Associate", "Customer Success Manager", "Telecaller", "Real Estate Agent", "Sales Trainer", "Merchandiser",

            // HR & Recruitment
            "HR Recruiter", "Talent Acquisition Specialist", "HR Generalist", "HR Manager", 
            "Technical Recruiter", "Training and Development Specialist", "Compensation and Benefits Analyst", "Employee Engagement Specialist",

            // Finance, Banking & Accounting
            "Accountant", "Chartered Accountant", "Financial Analyst", "Investment Banker", 
            "Credit Analyst", "Loan Officer", "Bookkeeper", "Audit Associate", "Tax Consultant", "Insurance Agent",

            // Customer Support & Operations
            "Customer Care Executive", "BPO Associate", "Chat Support Executive", 
            "Technical Support Executive", "Call Center Agent", "Guest Relations Executive", "Front Desk Officer",

            // Education, Training & Healthcare
            "School Teacher", "Online Tutor", "Academic Counselor", "Corporate Trainer", 
            "Instructional Designer", "Content Reviewer", "Medical Scribe", "Hospital Administrator", "Clinical Research Coordinator",

            // Legal, Compliance, Media & Writing
            "Legal Advisor", "Corporate Lawyer", "Compliance Officer", "Contract Administrator", "Paralegal",
            "Journalist", "News Reporter", "Translator", "Interpreter", "Proofreader", "Technical Writer", "Video Producer", "Podcast Host",

            // Hospitality, Aviation, Logistics & Misc
            "Hotel Manager", "Chef", "F&B Manager", "Travel Consultant", "Tour Guide", "Flight Attendant", "Ground Staff Executive",
            "Delivery Partner", "Warehouse Supervisor", "Data Entry Operator", "Quality Controller", "Safety Officer"
        ];

        const LOCATIONS = [
            "Chennai","Bangalore","Hyderabad","Mumbai","Delhi","Pune","Kolkata",
            "Ahmedabad","Jaipur","Lucknow","Indore","Chandigarh","Noida","Gurgaon",
            "Remote","India","USA","UK","Canada","Australia","Singapore"
        ];

        let selIdx = -1;

        function showSuggestions(type) {
            const input = document.getElementById(type === 'job' ? 'jobtitle' : 'location');
            const list  = document.getElementById(type === 'job' ? 'jobSuggestions' : 'locationSuggestions');
            const pool  = type === 'job' ? JOB_ROLES : LOCATIONS;
            const val   = input.value.toLowerCase().trim();

            list.innerHTML = '';
            selIdx = -1;

            const matches = val ? pool.filter(i => i.toLowerCase().includes(val)) : [];
            if (!matches.length) { list.classList.remove('active'); return; }

            matches.forEach(item => {
                const div = document.createElement('div');
                div.className = 'suggestion-item';
                div.textContent = item;
                div.addEventListener('mousedown', e => { e.preventDefault(); input.value = item; list.classList.remove('active'); });
                list.appendChild(div);
            });
            list.classList.add('active');
        }

        function handleKeyNav(e, type) {
            const list  = document.getElementById(type === 'job' ? 'jobSuggestions' : 'locationSuggestions');
            const input = document.getElementById(type === 'job' ? 'jobtitle' : 'location');
            const items = list.querySelectorAll('.suggestion-item');
            if (!list.classList.contains('active') || !items.length) return;
            if (e.key === 'ArrowDown') { e.preventDefault(); selIdx = (selIdx+1) % items.length; refresh(items); }
            else if (e.key === 'ArrowUp') { e.preventDefault(); selIdx = selIdx<=0 ? items.length-1 : selIdx-1; refresh(items); }
            else if (e.key === 'Enter' && selIdx >= 0) { e.preventDefault(); input.value = items[selIdx].textContent; list.classList.remove('active'); selIdx=-1; }
        }

        function refresh(items) { items.forEach((el,i) => el.classList.toggle('selected', i===selIdx)); }

        document.addEventListener('click', e => {
            if (!e.target.matches('input[type="text"]')) {
                document.querySelectorAll('.suggestions-list').forEach(l => l.classList.remove('active'));
                selIdx = -1;
            }
        });

        function onFileChange(e) {
            const file = e.target.files[0];
            const status = document.getElementById('fileStatus');
            if (file) {
                const valid = ['.txt','.pdf','.docx','.doc'].some(ext => file.name.toLowerCase().endsWith(ext));
                if (valid) { status.textContent = '✅ ' + file.name; status.style.color = '#34d399'; }
                else { alert('Unsupported file format. Use PDF, DOCX, or TXT.'); e.target.value=''; status.textContent='Supported: PDF, DOCX, TXT'; status.style.color=''; }
            }
        }

        function startSearch() {
            const title = document.getElementById('jobtitle').value.trim();
            const loc   = document.getElementById('location').value.trim();
            if (!title || !loc) { alert('Please enter both Job Title and Location.'); return false; }
            document.getElementById('loading').classList.add('show');
            document.getElementById('searchBtn').disabled = true;
            return true;
        }
    </script>
</body>
</html>
"""


def get_results_html():
    """Return Jinja2-compatible HTML template for job results."""
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Results: {{ job_title }} in {{ location }}</title>
    <meta name="description" content="Job search results for {{ job_title }} in {{ location }}.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        *, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
        :root {
            --primary: #e62429;
            --primary-dark: #b31b20;
            --secondary: #6cb4ee;
            --accent: #0047b3;
            --bg: #090c15;
            --surface: #12182b;
            --surface2: #1c2541;
            --border: rgba(230, 36, 41, 0.25);
            --text: #f0f4f8;
            --text-muted: #8f9bb3;
            --radius: 14px;
        }
        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            padding: 24px;
        }
        body::before {
            content: '';
            position: fixed;
            width: 500px; height: 500px;
            border-radius: 50%;
            background: var(--primary);
            filter: blur(100px);
            opacity: 0.1;
            top: -120px; left: -120px;
            pointer-events: none;
        }

        .page { max-width: 860px; margin: 0 auto; }

        /* Header */
        .hero {
            background: linear-gradient(135deg, var(--primary) 0%, #c01e23 50%, var(--accent) 100%);
            border-radius: 22px;
            padding: 36px 36px 30px;
            margin-bottom: 28px;
            position: relative;
            overflow: hidden;
            animation: fadeUp 0.45s ease both;
        }
        .hero::after {
            content: '';
            position: absolute;
            inset: 0;
            background: url("data:image/svg+xml,%3Csvg width='40' height='40' viewBox='0 0 40 40' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23fff' fill-opacity='0.04'%3E%3Ccircle cx='20' cy='20' r='2'/%3E%3C/g%3E%3C/svg%3E");
        }
        @keyframes fadeUp { from{opacity:0;transform:translateY(18px)} to{opacity:1;transform:translateY(0)} }

        .back-btn {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(255,255,255,0.18);
            color: #fff;
            text-decoration: none;
            padding: 7px 16px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 16px;
            transition: background 0.2s;
            position: relative;
        }
        .back-btn:hover { background: rgba(255,255,255,0.28); }

        .hero h1 { font-size: 1.85rem; font-weight: 800; color: #fff; position: relative; letter-spacing: -0.5px; }
        .hero .subtitle { color: rgba(255,255,255,0.82); margin-top: 6px; font-size: 0.95rem; position: relative; }

        .meta-row {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 18px;
            position: relative;
        }
        .meta-chip {
            background: rgba(255,255,255,0.15);
            color: #fff;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.82rem;
            font-weight: 600;
        }
        .count-chip {
            background: rgba(255,255,255,0.25);
            color: #fff;
            padding: 6px 16px;
            border-radius: 20px;
            font-size: 0.9rem;
            font-weight: 700;
        }

        .skills-row {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 14px;
            position: relative;
        }
        .skill-badge {
            background: rgba(255,255,255,0.15);
            color: #fff;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.78rem;
            font-weight: 500;
        }

        /* Job Cards */
        .section-title {
            font-size: 1rem;
            font-weight: 700;
            color: var(--secondary);
            text-transform: uppercase;
            letter-spacing: 0.8px;
            margin-bottom: 14px;
        }

        .jobs-grid {
            display: flex;
            flex-direction: column;
            gap: 14px;
        }

        .job-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 20px 22px;
            display: flex;
            align-items: flex-start;
            gap: 16px;
            transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
            animation: fadeUp 0.4s ease both;
            text-decoration: none;
            color: inherit;
        }
        .job-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 28px rgba(108,99,255,0.18);
            border-color: var(--primary);
        }

        .job-emoji {
            font-size: 1.6rem;
            flex-shrink: 0;
            width: 44px;
            height: 44px;
            background: var(--surface2);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .job-info { flex: 1; min-width: 0; }
        .job-title {
            font-weight: 700;
            font-size: 1rem;
            color: var(--text);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .job-company {
            color: var(--text-muted);
            font-size: 0.88rem;
            margin-top: 3px;
        }
        .job-source-badge {
            display: inline-block;
            background: rgba(108,99,255,0.18);
            color: var(--secondary);
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 0.75rem;
            font-weight: 600;
            margin-top: 7px;
        }
        .job-arrow {
            color: var(--text-muted);
            font-size: 1.1rem;
            flex-shrink: 0;
            align-self: center;
            transition: color 0.2s, transform 0.2s;
        }
        .job-card:hover .job-arrow { color: var(--primary); transform: translateX(3px); }

        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: var(--text-muted);
        }
        .empty-state p { margin-top: 12px; font-size: 0.95rem; }

        footer {
            text-align: center;
            color: var(--text-muted);
            font-size: 0.82rem;
            margin-top: 36px;
            padding-bottom: 16px;
        }
    </style>
</head>
<body>
<div class="page">
    <!-- Hero -->
    <div class="hero">
        <a href="/" class="back-btn">← New Search</a>
        <h1>🔥 Job Results</h1>
        <p class="subtitle">Showing opportunities for <strong>{{ job_title }}</strong> in <strong>{{ location }}</strong></p>
        <div class="meta-row">
            <span class="meta-chip">📌 {{ job_title }}</span>
            <span class="meta-chip">📍 {{ location }}</span>
            {% if experience and experience != 'any' %}
            <span class="meta-chip">🎯 {{ experience_label }}</span>
            {% endif %}
            <span class="count-chip">{{ jobs|length }} Results</span>
        </div>
        {% if skills %}
        <div class="skills-row">
            <span style="color:rgba(255,255,255,0.7);font-size:0.8rem;align-self:center;">🎯 Skills matched:</span>
            {% for skill in skills %}
            <span class="skill-badge">{{ skill }}</span>
            {% endfor %}
        </div>
        {% endif %}
    </div>

    <!-- Results -->
    {% if jobs %}
    <p class="section-title">All Opportunities</p>
    <div class="jobs-grid">
        {% for job in jobs %}
        <a class="job-card" href="{{ job.link }}" target="_blank" rel="noopener">
            <div class="job-emoji">{{ job.emoji }}</div>
            <div class="job-info">
                <div class="job-title">{{ job.title }}</div>
                <div class="job-company">{{ job.company }}</div>
                <span class="job-source-badge">{{ job.source }}</span>
            </div>
            <span class="job-arrow">→</span>
        </a>
        {% endfor %}
    </div>
    {% else %}
    <div class="empty-state">
        <span style="font-size:3rem">😔</span>
        <p>No results found. Try different keywords or location.</p>
    </div>
    {% endif %}

    <footer>
        <p>✨ Results from LinkedIn · Indeed · Naukri · Internshala · Monster · Google Jobs</p>
        <p style="margin-top:6px">Click any card to apply directly on the job portal</p>
    </footer>
</div>
</body>
</html>
"""
