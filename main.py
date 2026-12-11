import os
import time
from typing import Optional

from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

try:
    from google import genai
except Exception:
    genai = None

app = FastAPI(title="Smart Placement Preparation System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="templates")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
gemini_client = None
if GEMINI_API_KEY and genai is not None:
    try:
        gemini_client = genai.Client(api_key=GEMINI_API_KEY)
    except Exception as e:
        print("GEMINI CLIENT INIT ERROR:", e)


def generate_gemini_feedback(
    user_name: str,
    degree: str,
    cgpa: float,
    role: str,
    ats_score: int,
    skills: list,
) -> list:
    fallback_tips = [
        f"{role or 'Target role'} se jude 1-2 strong hands-on projects aur live links CV mein highlight karein.",
        f"Detected skills ({', '.join(skills[:5]) if skills else 'core coding skills'}) ko role description ke keywords ke hisaab se align karein.",
        f"Current CGPA ({cgpa}) aur academic profile ke saath coding practice + interview prep consistent rakhein.",
    ]

    if not gemini_client:
        print("GEMINI FALLBACK ERROR: GEMINI_API_KEY missing hai.")
        return fallback_tips

    prompt = (
        f"Candidate: {user_name}, Degree: {degree or 'B.Tech'}, CGPA: {cgpa}, "
        f"Target Role: {role or 'Software Developer'}, ATS Score: {ats_score}/100, "
        f"Skills: {', '.join(skills) if skills else 'None'}. "
        "Give 3 concise, practical placement improvement tips in simple Hinglish/English bullets. "
        "Return only 3 short lines without markdown stars."
    )

    models_to_try = ["gemini-3.8-flash", "gemini-2.5-flash"]

    for model_name in models_to_try:
        for attempt in range(2):
            try:
                response = gemini_client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                )
                print(f"GEMINI LIVE RESPONSE ({model_name}):", response.text)
                lines = [
                    line.lstrip("-•*0123456789. ").strip()
                    for line in (response.text or "").splitlines()
                    if line.strip()
                ]
                if lines:
                    return lines[:3]
            except Exception as e:
                print(f"GEMINI FALLBACK ERROR ({model_name}, attempt {attempt + 1}):", e)
                if "503" in str(e) or "UNAVAILABLE" in str(e):
                    time.sleep(1.5)
                else:
                    break

    return fallback_tips


def analyze_resume_basic(resume_bytes: bytes, role: str) -> dict:
    sample_skills = ["Python", "JavaScript", "HTML", "CSS", "SQL"]
    score = 78 if resume_bytes else 50
    tips = [
        "Resume mein measurable impact aur project links add karein.",
        f"{role or 'Target role'} ke hisaab se relevant keywords include karein.",
    ]
    return {
        "score": score,
        "extracted_skills": sample_skills,
        "improvement_tips": tips,
    }


def get_opportunities(role: str, location: str, opportunity_type: str, cgpa: float) -> list:
    return [
        {
            "title": role or "Software Developer",
            "company": "Hiring Partner",
            "type": opportunity_type if opportunity_type in ("Job", "Internship") else "Job",
            "platform": "Portal",
            "deadline": "2026-12-30",
            "days_left": 32,
            "required_cgpa": 6.5,
            "match_score": 85,
            "eligible": cgpa >= 6.5,
            "apply_link": "https://www.linkedin.com/jobs/",
        }
    ]


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {})


@app.post("/analyze-and-find-jobs")
async def analyze_and_find_jobs(
    resume: UploadFile = File(...),
    marksheet: Optional[UploadFile] = File(None),
    user_name: str = Form("Candidate"),
    user_email: str = Form("candidate@example.com"),
    degree: str = Form(""),
    cgpa: str = Form("0"),
    tenth_twelfth: str = Form(""),
    opportunity_type: str = Form("All"),
    job_role: str = Form("Software Developer"),
    location: str = Form("India"),
):
    try:
        resume_bytes = await resume.read()
        _ = await marksheet.read() if marksheet else b""

        try:
            cgpa_val = float(str(cgpa).replace("%", "").strip() or 0)
        except ValueError:
            cgpa_val = 0.0

        ats = analyze_resume_basic(resume_bytes, job_role)
        gemini_tips = generate_gemini_feedback(
            user_name=user_name,
            degree=degree,
            cgpa=cgpa_val,
            role=job_role,
            ats_score=ats["score"],
            skills=ats["extracted_skills"],
        )
        ats["gemini_ai_tips"] = gemini_tips

        options = get_opportunities(
            role=job_role,
            location=location,
            opportunity_type=opportunity_type,
            cgpa=cgpa_val,
        )

        return JSONResponse(
            content={
                "status": "success",
                "candidate": {
                    "name": user_name,
                    "email": user_email,
                    "degree": degree,
                    "cgpa": cgpa_val,
                    "tenth_twelfth": tenth_twelfth,
                },
                "specific_eligibility": {
                    "min_cgpa": 6.5,
                    "allowed_branches": [degree] if degree else ["CS / IT / ECS"],
                    "preferred_type": opportunity_type,
                },
                "ats_analysis": ats,
                "jobs_from_cache": False,
                "total_options": len(options),
                "all_options_with_deadline": options,
            }
        )
    except Exception as e:
        print("ENDPOINT ERROR (/analyze-and-find-jobs):", e)
        return JSONResponse(status_code=500, content={"detail": str(e)})
