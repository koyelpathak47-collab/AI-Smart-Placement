# AI-Powered Smart Placement Preparation System

An end-to-end web application built with **FastAPI**, **Python**, and **Google Gemini AI** to streamline campus placement preparation. It evaluates resumes through ATS scoring, checks academic eligibility for jobs and internships with deadline tracking, suggests actionable improvements, and provides structured preparation resources.

---

## Features

- **CV & Marksheet Upload:** Upload a resume (PDF) and academic marksheet along with profile details (branch, CGPA, 10th/12th scores, preferred role, and location).
- **ATS Resume Evaluation:** Analyzes uploaded resumes to generate an ATS compatibility score, extract key technical skills, and provide improvement tips.
- **AI-Powered Career Feedback:** Uses the Google GenAI SDK (Gemini) with retry and model fallback handling to deliver personalized placement advice.
- **Eligibility & Opportunity Discovery:** Filters and displays relevant job and internship listings with required CGPA, match scores, application deadlines, and direct apply links.
- **Structured Preparation Guide:** Helps candidates align their preparation with target roles and domains using curated study materials and video resources.

---

## Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **Frontend:** HTML5, CSS3, JavaScript, Jinja2 Templates
- **AI Integration:** Google GenAI SDK (`google-genai`)
- **Environment Management:** `python-dotenv`, Python Virtual Environment (`venv`)

---

## Project Structure

```text
placement_ai/
├── main.py                 # FastAPI backend, ATS logic, Gemini AI integration & API routes
├── templates/
│   └── index.html          # Frontend web interface
├── data/                   # Local data/cache files (if applicable)
├── .env.example            # Environment variable template
├── .gitignore              # Excludes venv, .env, and __pycache__ from Git
└── README.md               # Project documentation
```


## Local Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/koyelpathak47-collab/AI-Smart-Placement.git
   cd AI-Smart-Placement
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   ```
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

3. **Install required dependencies:**
   ```bash
   pip install fastapi uvicorn jinja2 python-multipart python-dotenv google-genai
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory and add your Google AI Studio API key:
   ```env
   GEMINI_API_KEY=your_google_ai_studio_api_key_here
   ```

5. **Run the application:**
   ```bash
   uvicorn main:app --reload
   ```

6. **Open in browser:**
   Navigate to `[http://127.0.0.1:8000/](http://127.0.0.1:8000/)` to use the application.

---

## Security Note

Never commit your `.env` file or hardcode your real `GEMINI_API_KEY` into `main.py` before pushing to GitHub. Ensure `.env` and `venv/` are listed inside `.gitignore`.

---

## Future Enhancements

- Real-time job board aggregation with live deadline alerts
- Company-specific mock interview question generator
- Cloud deployment for public live access

---

## Author

**Koyel Pathak**  
B.Tech in Electronics & Computer Science (ECS)  
LinkedIn: [linkedin.com/in/koyel-pathak-a55537327](https://www.linkedin.com/in/koyel-pathak-a55537327)
