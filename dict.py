student = { 
    "name": "Sita",
    "age": 20,
    "course": "AI Engineering"
}
print(student["name"])

email = student.get("email", "Not providedd")
print(f"email: {email}")

student["grade"] = "A"
student["age"] = 21
print(student)


