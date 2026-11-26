# AI-Powered Interview Question Generator

A beginner-friendly Python project that creates interview question sets tailored to an internship role and candidate skills. It uses a local CSV question bank and selects a balanced mix of technical, behavioral, and role-specific questions.

## Features
- Role and skills-based question selection
- Technical, behavioral, and role-specific categories
- Beginner, Intermediate, Advanced, or Mixed difficulty filtering
- Saves generated questions to `generated_questions.txt`
- Runs offline; no API key required

## Files
- `main.py` — generator program
- `question_bank.csv` — sample question dataset
- `requirements.txt` — dependencies (standard Python only)

## Run
1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Run: `python main.py`
4. Enter a role, skills, number of questions, and difficulty.

## Example
Role: Machine Learning Intern
Skills: Python, pandas, machine learning
Number of questions: 8
Difficulty: Mixed

## Notes
This sample uses a question-bank approach to demonstrate the workflow. It is not connected to a GPT or LLaMA API. A language-model API can be added later for dynamic question generation. Review questions for relevance and fairness before use; do not use this tool to make hiring decisions.
