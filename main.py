import csv
import random
from pathlib import Path

DATA_FILE = Path(__file__).parent / "question_bank.csv"

def load_bank():
    with DATA_FILE.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def generate_questions(role, skills, count=8, difficulty="Mixed"):
    bank = load_bank()
    role_l = role.lower()
    skill_terms = [s.strip().lower() for s in skills.split(",") if s.strip()]
    matching = []
    for item in bank:
        tags = (item["skills"] + " " + item["role"]).lower()
        if any(s in tags for s in skill_terms) or role_l in item["role"].lower() or "general" in item["role"].lower():
            matching.append(item)
    if not matching:
        matching = bank

    if difficulty != "Mixed":
        filtered = [q for q in matching if q["difficulty"].lower() == difficulty.lower()]
        if filtered:
            matching = filtered

    technical = [q for q in matching if q["category"] == "Technical"]
    behavioral = [q for q in matching if q["category"] == "Behavioral"]
    role_specific = [q for q in matching if q["category"] == "Role-specific"]
    random.shuffle(technical); random.shuffle(behavioral); random.shuffle(role_specific)

    # Aim for a balanced set across categories, then fill remaining slots.
    selected = []
    groups = [technical, behavioral, role_specific]
    while len(selected) < count and any(groups):
        for group in groups:
            if group and len(selected) < count:
                selected.append(group.pop())
    return selected

def main():
    print("=== AI-Powered Interview Question Generator ===")
    role = input("Enter internship role (e.g., Machine Learning Intern): ").strip() or "Intern"
    skills = input("Enter candidate skills, comma-separated (e.g., Python, pandas): ").strip()
    try:
        count = int(input("Number of questions (default 8): ") or "8")
        count = max(1, min(count, 30))
    except ValueError:
        count = 8
    difficulty = input("Difficulty (Beginner/Intermediate/Advanced/Mixed; default Mixed): ").strip() or "Mixed"
    questions = generate_questions(role, skills, count, difficulty)

    print(f"\nRole: {role}\nSkills: {skills or 'Not provided'}\n")
    for i, q in enumerate(questions, 1):
        print(f"{i}. [{q['category']} | {q['difficulty']}] {q['question']}")

    output = Path(__file__).parent / "generated_questions.txt"
    with output.open("w", encoding="utf-8") as f:
        f.write(f"Role: {role}\nSkills: {skills or 'Not provided'}\n\n")
        for i, q in enumerate(questions, 1):
            f.write(f"{i}. [{q['category']} | {q['difficulty']}] {q['question']}\n")
    print(f"\nSaved to: {output.name}")

if __name__ == "__main__":
    main()
