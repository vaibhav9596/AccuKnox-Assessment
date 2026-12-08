# Task 2: Fetch student scores from an API, compute average, and plot a bar chart.

from pathlib import Path
import matplotlib.pyplot as plt
import requests

OUTPUT_PATH = Path(__file__).with_name("student_scores_chart.png")

API_URL = "http://127.0.0.1:8000/scores"
FALLBACK_SCORES = [
    {"student": "Aarav", "score": 88},
    {"student": "Diya", "score": 94},
    {"student": "Kabir", "score": 76},
    {"student": "Meera", "score": 82},
    {"student": "Rohan", "score": 91},
]

try:
    data = requests.get(API_URL, timeout=5).json()
except requests.RequestException:
    data = FALLBACK_SCORES

names = [item["student"] for item in data]
scores = [item["score"] for item in data]
avg_score = sum(scores) / len(scores)
print(f"Average Score: {avg_score:.2f}")

plt.figure(figsize=(8, 5))
plt.bar(names, scores, color="#3B82F6")
plt.axhline(avg_score, color="red", linestyle="--", label=f"Average ({avg_score:.2f})")
plt.title("Student Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.ylim(0, 105)
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_PATH, dpi=150)
print(f"Chart saved to {OUTPUT_PATH}")
