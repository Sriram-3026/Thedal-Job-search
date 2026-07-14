# 🚀 Thedal

**Find Your Jobs in One Click**

**Thedal** (meaning "Search" or "Quest" in Tamil) is a modern, fast, and free job aggregator portal. Instead of visiting multiple websites, users can simply type their desired role and location in one place. Thedal automatically routes them to the best job listings across top platforms with the exact search parameters applied.

## 🌟 Features

- **Multi-Platform Search:** Automatically generates highly accurate search links for:
  - LinkedIn
  - Indeed
  - Naukri
  - Internshala (For Freshers)
  - Monster India
  - Google Jobs
- **Experience Level Filtering:** Easily filter jobs by Any, Fresher (0-1 yr), Junior (1-3 yrs), Mid-Level (3-5 yrs), or Senior (5+ yrs).
- **Smart Autocomplete:** Pre-loaded with over 150+ highly searched Tech and Non-Tech job titles to help users find exactly what they are looking for.
- **Premium UI / UX:** Designed with a sleek Marvel Spider-Man inspired theme (Crimson Red, Deep Web Blue, and Gold), fully responsive for both Mobile and Desktop screens.
- **Backend URL Mapping:** Cleans and formats complex job titles (e.g., "Project Manager (Non-Tech)") into clean URL slugs so external job boards never break.

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Web Server:** Gunicorn (For Production)
- **Hosting:** Render.com

## 🚀 Local Setup

To run this project locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/Job-Automation.git
   cd Job-Automation
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask App:**
   ```bash
   python Job_bot.py
   ```
   Or simply double click the `Start_Job_Portal.bat` file if you are on Windows!

4. **Open in Browser:**
   Go to `http://127.0.0.1:5000`

## ☁️ Deployment

This project is configured to be easily deployed on **Render** using their free tier.
- A `Procfile` is included to automatically start the Gunicorn server.
- `requirements.txt` contains all necessary dependencies.
- Simply link this GitHub repository to a new Render Web Service and it will deploy automatically.

---
*Built with ❤️ for a seamless job hunting experience.*
