import re
from typing import List

DEFAULT_SKILLS = [
    "python",
    "java",
    "spring boot",
    "fastapi",
    "nlp",
    "machine learning",
    "data science",
    "sql",
    "aws",
    "docker",
    "kubernetes",
    "react",
    "microservices",
    "cloud",
    "api",
]

EXPERIENCE_PATTERN = re.compile(r"(\d+)\+?\s+years?")


def extract_resume_text(raw_text: str) -> str:
    cleaned = raw_text.strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned


def normalize_text(raw_text: str) -> str:
    text = raw_text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_skills(text: str) -> List[str]:
    normalized = normalize_text(text)
    found = [skill for skill in DEFAULT_SKILLS if skill in normalized]
    return found


def extract_experience_years(text: str) -> int:
    normalized = normalize_text(text)
    matches = EXPERIENCE_PATTERN.findall(normalized)
    if not matches:
        return 0
    values = [int(value) for value in matches if value.isdigit()]
    return max(values) if values else 0
