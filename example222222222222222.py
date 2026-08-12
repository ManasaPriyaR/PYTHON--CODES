def evaluate_subject(subject_name, marks, name, cls, section):
    if not (0 <= marks <= 100):
        print(f"error: mark should be between 0 and 100 only")
        return
    
    status = "fail" if marks < 50 else "pass"
    print(f"{name} | Class {cls} | Section {section} | {subject_name} marks: {marks} -> {status}")
    
    if marks >= 50:
        if marks < 60:
            grade = "good"
        elif marks < 80:
            grade = "very good"
        else:
            grade = "outstanding"
        print(f"{name} | Class {cls} | Section {section} | {subject_name} marks: {marks} -> grade: {grade}")

# --- main program ---
name = input("enter name: ")

Class = int(input("enter class (1 to 10): "))
if not (0 < Class < 11):
    print("invalid class")
    exit()

section = input("enter section (A/B/C): ").upper()
if section not in ("A", "B", "C"):
    print("invalid section")
    exit()

subjects = ["maths", "english", "science", "social", "spiritual"]
marks_list = []

for subj in subjects:
    m = float(input(f"enter {subj} marks: "))
    evaluate_subject(subj, m, name, Class, section)
    marks_list.append(m)

total = sum(marks_list)
average = total / len(marks_list)
print("total marks:", total)
print("average marks:", average)