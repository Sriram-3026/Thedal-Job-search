import os
import sys

# Fix Unicode output on Windows terminals
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
import webbrowser
import threading
import requests
from bs4 import BeautifulSoup
from flask import Flask, request, jsonify, render_template_string, cli
import logging
import PyPDF2

from display_search import get_search_form_html, get_results_html

# Hide Flask development warnings and request logs
cli.show_server_banner = lambda *args: None
logging.getLogger('werkzeug').disabled = True

app = Flask(__name__)

# ─────────────────────────────────────────────
# Resume Skill Extraction
# ─────────────────────────────────────────────

def extract_resume_skills(resume_file_storage):
    """Extract skills from an uploaded resume file (TXT, PDF, DOCX)."""
    common_skills = [
        "python", "java", "javascript", "sql", "html", "css", "react", "angular",
        "nodejs", "django", "flask", "mongodb", "mysql", "postgresql", "git",
        "power bi", "powerbi", "tableau", "excel", "data analyst", "analytics",
        "aws", "azure", "docker", "kubernetes", "machine learning", "ai",
        "spring", "fastapi", "rest api", "graphql", "linux", "windows"
    ]

    resume_text = ""
    filename = resume_file_storage.filename.lower()

    try:
        if filename.endswith(".pdf"):
            pdf_reader = PyPDF2.PdfReader(resume_file_storage)
            for page in pdf_reader.pages:
                resume_text += page.extract_text() or ""

        elif filename.endswith((".docx", ".doc")):
            try:
                from docx import Document
                doc = Document(resume_file_storage)
                for para in doc.paragraphs:
                    resume_text += para.text + " "
            except ImportError:
                print("python-docx not installed, skipping DOCX.")

        else:  # TXT or plain text
            resume_text = resume_file_storage.read().decode("utf-8", errors="ignore")

        resume_text = resume_text.lower()
        found = [s for s in common_skills if s in resume_text]
        return found if found else common_skills[:5]

    except Exception as e:
        print(f"Resume parsing error: {e}")
        return common_skills[:5]


# ─────────────────────────────────────────────
# Job Fetchers
# ─────────────────────────────────────────────

# Experience level mappings per portal
EXP_MAP = {
    # value -> (label, linkedin_f_E, indeed_explvl, naukri_exp, internshala_fresher)
    "any":     ("Any Experience",      "",        "",             "",       False),
    "fresher": ("Fresher (0-1 yr)",    "1,2",     "entry_level",  "0to1",   True),
    "junior":  ("Junior (1-3 yrs)",    "2,3",     "entry_level",  "1to3",   False),
    "mid":     ("Mid-Level (3-5 yrs)", "3,4",     "mid_level",    "3to5",   False),
    "senior":  ("Senior (5+ yrs)",     "5,6",     "senior_level", "5to10",  False),
}


def fetch_jobs_general(job_title, location, experience="any"):
    """Build direct search URLs for major job portals."""
    from urllib.parse import quote_plus
    import re
    t = quote_plus(job_title)
    l = quote_plus(location)
    
    # Create clean slugs for URLs that require hyphen-separated paths
    job_slug = re.sub(r'[^a-z0-9]+', '-', job_title.lower()).strip('-')
    loc_slug = re.sub(r'[^a-z0-9]+', '-', location.lower()).strip('-')

    label, li_exp, indeed_exp, naukri_exp, _ = EXP_MAP.get(experience, EXP_MAP["any"])

    # Build LinkedIn experience filter param
    li_exp_param = f"&f_E={li_exp}" if li_exp else ""
    # Build Indeed experience filter param
    indeed_exp_param = f"&explvl={indeed_exp}" if indeed_exp else ""
    # Build Naukri experience range in URL
    naukri_exp_param = f"&experience={naukri_exp}" if naukri_exp else ""

    return [
        {
            "source": "Google Jobs",
            "title": f"{job_title} jobs in {location}",
            "company": "Google Search",
            "link": f"https://www.google.com/search?q={t}+{experience}+jobs+in+{l}",
            "emoji": "\U0001f50d"
        },
        {
            "source": "LinkedIn",
            "title": f"{job_title} — {location}",
            "company": "LinkedIn Jobs",
            "link": f"https://www.linkedin.com/jobs/search/?keywords={t}&location={l}{li_exp_param}",
            "emoji": "\U0001f517"
        },
        {
            "source": "Indeed",
            "title": f"{job_title} — {location}",
            "company": "Indeed India",
            "link": f"https://in.indeed.com/jobs?q={t}&l={l}{indeed_exp_param}",
            "emoji": "\U0001f4bc"
        },
        {
            "source": "Naukri",
            "title": f"{job_title} — {location}",
            "company": "Naukri.com",
            "link": f"https://www.naukri.com/{job_slug}-jobs-in-{loc_slug}{naukri_exp_param}",
            "emoji": "\U0001f4bc"
        },
        {
            "source": "Monster India",
            "title": f"{job_title} — {location}",
            "company": "MonsterIndia",
            "link": f"https://www.monsterindia.com/srp/results?query={t}&locations={l}",
            "emoji": "\U0001f479"
        },
    ]


def fetch_internshala_jobs(job_title, location, experience="any"):
    """Scrape Internshala for fresher jobs."""
    jobs = []
    # Only fetch from Internshala for fresher/junior/any
    _, _, _, _, is_fresher_portal = EXP_MAP.get(experience, EXP_MAP["any"])
    if experience in ("mid", "senior"):
        return jobs  # Internshala is a fresher portal, skip for senior roles
    try:
        import re
        job_slug = re.sub(r'[^a-z0-9]+', '-', job_title.lower()).strip('-')
        loc_slug = re.sub(r'[^a-z0-9]+', '-', location.lower()).strip('-')
        url = f"https://internshala.com/fresher-jobs/{job_slug}-jobs-in-{loc_slug}/"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.text, "html.parser")

        for card in soup.find_all("div", class_="internship_meta"):
            title_el = card.find("a", class_="view_detail_button")
            comp_el = card.find("a", class_="link_display_like_text")
            if title_el and comp_el:
                jobs.append({
                    "source": "Internshala",
                    "title": title_el.text.strip(),
                    "company": comp_el.text.strip(),
                    "link": "https://internshala.com" + (title_el.get("href") or ""),
                    "emoji": "\U0001f393"
                })
    except Exception as e:
        print(f"Internshala fetch error: {e}")
    return jobs


def fetch_linkedin_jobs(job_title, location):
    """Fetch LinkedIn public job listings."""
    from urllib.parse import quote_plus
    jobs = []
    try:
        url = (
            f"https://www.linkedin.com/jobs/api/seeMoreJobPostings/search"
            f"?keywords={quote_plus(job_title)}&location={quote_plus(location)}&f_TPR=r86400"
        )
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.text, "html.parser")
        for card in soup.find_all("li"):
            title_el = card.find("h3", class_="base-search-card__title")
            comp_el = card.find("h4", class_="base-search-card__subtitle")
            link_el = card.find("a", class_="base-card__full-link")
            if title_el and comp_el:
                jobs.append({
                    "source": "LinkedIn",
                    "title": title_el.text.strip(),
                    "company": comp_el.text.strip(),
                    "link": (link_el["href"].split("?")[0] if link_el else "https://linkedin.com/jobs"),
                    "emoji": "🔗"
                })
    except Exception as e:
        print(f"LinkedIn fetch error: {e}")
    return jobs


def fetch_naukri_jobs(job_title, location):
    """Scrape Naukri.com for jobs."""
    import re
    jobs = []
    try:
        job_slug = re.sub(r'[^a-z0-9]+', '-', job_title.lower()).strip('-')
        loc_slug = re.sub(r'[^a-z0-9]+', '-', location.lower()).strip('-')
        url = f"https://www.naukri.com/{job_slug}-jobs-in-{loc_slug}"
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.text, "html.parser")
        for card in soup.find_all("div", class_="sjw_baseCard"):
            title_el = card.find("a", class_="title")
            comp_el = card.find("a", class_="subTitle grey")
            exp_el = card.find("span", class_="expwdth")
            if title_el and comp_el:
                jobs.append({
                    "source": "Naukri",
                    "title": title_el.text.strip(),
                    "company": comp_el.text.strip() + (f" ({exp_el.text.strip()})" if exp_el else ""),
                    "link": "https://naukri.com" + (title_el.get("href") or ""),
                    "emoji": "💼"
                })
    except Exception as e:
        print(f"Naukri fetch error: {e}")
    return jobs


def fetch_indeed_jobs(job_title, location):
    """Scrape Indeed India for jobs."""
    from urllib.parse import quote_plus
    jobs = []
    try:
        url = f"https://in.indeed.com/jobs?q={quote_plus(job_title)}&l={quote_plus(location)}"
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.text, "html.parser")
        for card in soup.find_all("div", class_="job_seen_beacon"):
            title_el = card.find("h2", class_="jobTitle")
            comp_el = card.find("span", class_="companyName")
            loc_el = card.find("div", class_="companyLocation")
            link_el = card.find("a", href=True)
            if title_el and comp_el:
                href = link_el["href"] if link_el else ""
                full_link = ("https://in.indeed.com" + href) if href.startswith("/") else href
                jobs.append({
                    "source": "Indeed",
                    "title": title_el.text.strip(),
                    "company": comp_el.text.strip() + (f" · {loc_el.text.strip()}" if loc_el else ""),
                    "link": full_link or "https://in.indeed.com",
                    "emoji": "💼"
                })
    except Exception as e:
        print(f"Indeed fetch error: {e}")
    return jobs


# ─────────────────────────────────────────────
# Flask Routes
# ─────────────────────────────────────────────

@app.route("/")
def index():
    return render_template_string(get_search_form_html())


@app.route("/search", methods=["POST"])
def search():
    job_title = request.form.get("jobtitle", "").strip()
    location = request.form.get("location", "").strip()
    experience = request.form.get("experience", "any").strip()
    resume_file = request.files.get("resume")

    if not job_title or not location:
        return jsonify({"error": "Job title and location are required"}), 400

    # Resolve experience label
    exp_label, _, _, _, _ = EXP_MAP.get(experience, EXP_MAP["any"])

    skills = []
    if resume_file and resume_file.filename:
        skills = extract_resume_skills(resume_file)
        print(f"Resume parsed - skills: {', '.join(skills[:5])}")
    else:
        print("No resume uploaded.")

    print(f"\nSearching: '{job_title}' in '{location}' [{exp_label}]...")

    jobs = []

    # Portal search links (with experience filters in URLs)
    jobs.extend(fetch_jobs_general(job_title, location, experience))

    # Live scraped listings
    jobs.extend(fetch_linkedin_jobs(job_title, location))
    jobs.extend(fetch_naukri_jobs(job_title, location))
    jobs.extend(fetch_indeed_jobs(job_title, location))
    jobs.extend(fetch_internshala_jobs(job_title, location, experience))

    print(f"Total results: {len(jobs)}")

    return render_template_string(
        get_results_html(),
        jobs=jobs,
        job_title=job_title,
        location=location,
        experience=experience,
        experience_label=exp_label,
        skills=skills[:5]
    )


# ─────────────────────────────────────────────
# Entry Point
# ─────────────────────────────────────────────

if __name__ == "__main__":
    port = 5050
    url = f"http://127.0.0.1:{port}"
    print("\n" + "=" * 60)
    print("  THEDAL - FREE JOB SEARCH PORTAL")
    print("=" * 60)
    print(f"  Server running at: {url}")
    print("  Fill the form in your browser to search for jobs")
    print("  Press Ctrl+C to stop the server\n")

    # Open browser after a short delay so Flask is ready
    threading.Timer(1.2, lambda: webbrowser.open(url)).start()

    app.run(host="127.0.0.1", port=port, debug=False)