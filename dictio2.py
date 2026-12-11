student_scores = {
    "Ram": 85,
    "Sita": 92,
    "Gita": 78
}
Hari = student_scores.get("Hari", "Not provided")
print(f"Hari: {Hari}")

student_scores["Hari"] = 88
print(student_scores)

