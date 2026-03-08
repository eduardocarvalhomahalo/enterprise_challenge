import re
from typing import Dict, List


_PATTERNS = {
    "full_name": r"nome\s*:\s*(.+)",
    "passport_number": r"passaporte\s*:\s*([A-Z0-9]+)",
    "birth_date": r"data\s*de\s*nascimento\s*:\s*(\d{2}/\d{2}/\d{4})",
    "nationality": r"nacionalidade\s*:\s*(.+)",
    "email": r"email\s*:\s*([A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,})",
}


def _extract(text: str) -> Dict[str, str]:
    fields: Dict[str, str] = {}
    for key, pattern in _PATTERNS.items():
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            fields[key] = match.group(1).strip()
    return fields


def _validate(fields: Dict[str, str]) -> List[str]:
    issues: List[str] = []

    passport = fields.get("passport_number")
    if passport and not re.fullmatch(r"[A-Z0-9]{6,9}", passport, flags=re.IGNORECASE):
        issues.append("passport_number invalid format")

    birth = fields.get("birth_date")
    if birth and not re.fullmatch(r"\d{2}/\d{2}/\d{4}", birth):
        issues.append("birth_date invalid format")

    return issues


def extract_fields(text: str):
    fields = _extract(text)
    missing = [key for key in _PATTERNS.keys() if key not in fields]
    issues = _validate(fields)

    return {
        "fields": fields,
        "missing": missing,
        "issues": issues,
    }
