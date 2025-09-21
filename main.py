from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserAnswer(BaseModel):
    answers: list

CAREER_MAP = {
    "creative": ["Graphic Designer", "Content Creator", "UX Designer"],
    "analytical": ["Data Analyst", "Software Engineer", "Financial Analyst"],
    "teamwork": ["Project Manager", "HR Specialist", "Consultant"],
    "leadership": ["Team Lead", "Entrepreneur", "Product Manager"]
}

SKILL_KEYWORDS = {
    "creative": ["creative", "design", "art", "drawing", "imagination", "innovate"],
    "analytical": ["analyze", "logic", "solve", "numbers", "data", "research"],
    "teamwork": ["team", "collaborate", "help others", "group", "support"],
    "leadership": ["lead", "manage", "organize", "coordinate", "supervise"]
}

def detect_skills(answers):
    detected_skills = set()
    for ans in answers:
        ans_lower = ans.lower()
        for skill, keywords in SKILL_KEYWORDS.items():
            for kw in keywords:
                if kw in ans_lower:
                    detected_skills.add(skill)
    return detected_skills

@app.post("/analyze")
async def analyze_career(user: UserAnswer):
    answers = user.answers
    skills = detect_skills(answers)

    if not skills:
        return {"career_advice": "Could not detect skills. Please provide clearer answers."}

    careers = []
    steps = []
    for skill in skills:
        careers.extend(CAREER_MAP.get(skill, []))
        steps.append(f"Step 1: Work on {skill} projects or courses.")

    advice_text = f"Skills detected: {', '.join(skills)}\n\n"
    advice_text += f"Recommended careers: {', '.join(careers)}\n\n"
    advice_text += "Next steps:\n" + "\n".join(steps)

    return {"career_advice": advice_text}

@app.get("/")
def root():
    return {"message": "Career Advisor API running. Use /analyze endpoint."}
