def make_student(name,scores):
    """Create a student dictionary with names,scores, and average."""
    avg = sum(scores)/len(scores) if scores else 0
    return {
        "name": name,
        "scores": scores,
        "average": avg
    }

def class_summary(students):
    """Return the name of the student with the highest average score."""
    if not students:
        return None
    top_student = max(students, key=lambda s: s["average"])
    return top_student["name"]

student1 = make_student("Jimmy", [90, 95, 98])
student2 = make_student("Kim", [75, 87, 60])
student3 = make_student("Howard", [100, 100, 100])

students = [student1, student2, student3]
print("Top student:", class_summary(students))