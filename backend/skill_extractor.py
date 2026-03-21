"""
Skill Extractor - uses requests (no httpx dependency)
"""
from __future__ import annotations
import json, re, logging
from typing import Dict, Tuple
import requests

logger = logging.getLogger(__name__)

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_API_KEY = "REMOVED_API_KEY"
MODEL = "meta-llama/llama-3.1-8b-instruct:free"
MAX_LEN = 4000

RESUME_SYS = """You are an expert HR analyst. Extract skills from a resume and score proficiency 0-10.
RULES: Only extract skills explicitly mentioned. Never invent skills.
Score: 1-2=brief mention, 3-4=some experience, 5-6=solid, 7-8=expert, 9-10=industry leader.
Return ONLY valid JSON, no markdown. Format: {"skills": {"skill_name": score}}
Use lowercase_snake_case for skill names."""

JD_SYS = """You are an expert job description analyzer. Extract required skills, score 0-10.
RULES: Only extract skills explicitly required/preferred. Never invent.
Score: 1-3=nice to have, 4-6=preferred, 7-8=required, 9-10=must-have.
Return ONLY valid JSON, no markdown. Format: {"skills": {"skill_name": score}}
Use lowercase_snake_case for skill names."""


def _call_llm(system: str, text: str) -> str:
    resp = requests.post(
        OPENROUTER_API_URL,
        headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json",
                 "HTTP-Referer": "https://adaptai.app", "X-Title": "AdaptAI"},
        json={"model": MODEL,
              "messages": [{"role": "system", "content": system},
                           {"role": "user", "content": f"Extract skills. Return JSON only.\n\nTEXT:\n{text[:MAX_LEN]}"}],
              "temperature": 0.1, "max_tokens": 1500},
        timeout=60
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"].strip()


def _parse(raw: str) -> Dict[str, float]:
    raw = re.sub(r"```json\s*|```\s*", "", raw).strip()
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        m = re.search(r'\{.*\}', raw, re.DOTALL)
        parsed = json.loads(m.group()) if m else {}
    skills_data = parsed.get("skills", parsed)
    return {str(k).lower().strip(): max(0.0, min(10.0, float(v)))
            for k, v in skills_data.items()
            if isinstance(v, (int, float, str)) and str(v).replace('.','').isdigit()}


_KW = {
    "python": 5, "javascript": 5, "typescript": 5, "java": 5, "golang": 5, "rust": 6,
    "sql": 5, "react": 5, "nodejs": 5, "django": 5, "flask": 4, "fastapi": 5,
    "machine_learning": 6, "deep_learning": 7, "nlp": 7, "computer_vision": 7, "ai": 5,
    "aws": 5, "gcp": 5, "azure": 5, "docker": 5, "kubernetes": 6, "terraform": 6,
    "tensorflow": 6, "pytorch": 6, "scikit_learn": 5, "huggingface": 6,
    "git": 3, "linux": 4, "api": 4, "rest": 4, "graphql": 5, "microservices": 6,
    "data_analysis": 5, "pandas": 5, "numpy": 5, "tableau": 5, "power_bi": 5,
    "cybersecurity": 5, "devops": 5, "agile": 4, "scrum": 4, "jira": 3,
    "product_management": 5, "project_management": 5, "stakeholder_management": 5,
    "financial_modeling": 6, "excel": 4, "marketing": 5, "sales": 5, "crm": 4,
    "customer_success": 5, "leadership": 6, "communication": 4, "presentation": 4,
    "figma": 5, "ux_design": 5, "ui_design": 5, "user_research": 5,
    "data_science": 6, "analytics": 5, "statistics": 5, "research": 4,
    "system_design": 6, "architecture": 6, "c++": 5, "spring": 5,
}

def _fallback(text: str, mode: str = "resume") -> Dict[str, float]:
    t = text.lower().replace(" ", "_").replace("-", "_")
    found = {}
    for kw, base in _KW.items():
        cnt = t.count(kw)
        if cnt > 0:
            found[kw] = min(10.0, base + (cnt-1)*0.5) if mode == "resume" else float(base)
    return found


def extract_resume_skills(text: str) -> Tuple[Dict[str, float], str]:
    try:
        skills = _parse(_call_llm(RESUME_SYS, text))
        if skills:
            return skills, f"LLM extracted {len(skills)} skills from resume."
    except Exception as e:
        logger.warning("Resume LLM error: %s", e)
    skills = _fallback(text, "resume")
    return skills, f"Keyword fallback: {len(skills)} skills extracted."


def extract_jd_skills(text: str) -> Tuple[Dict[str, float], str]:
    try:
        skills = _parse(_call_llm(JD_SYS, text))
        if skills:
            return skills, f"LLM extracted {len(skills)} JD requirements."
    except Exception as e:
        logger.warning("JD LLM error: %s", e)
    skills = _fallback(text, "jd")
    return skills, f"Keyword fallback: {len(skills)} JD skills extracted."


def extract_text_from_pdf(file_bytes: bytes) -> str:
    try:
        import pdfplumber, io
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            return "\n".join(p.extract_text() or "" for p in pdf.pages)
    except Exception as e:
        logger.error("PDF error: %s", e)
        return ""
