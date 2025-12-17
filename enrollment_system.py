print("---------- ENROLLMENT SYSTEM PROGRAM ----------\n")

name = input("Full Name:")
address = input("Address: ")
age = int(input("Age: "))

courses = ["BSIT", "BSCS", "BSCPE"]
subjects = ["Applications Development and Emerging Technologies", "Fundamentals of Operating Systems", "Free Elective 2", "Information Assurance and Security 1", "Networking and Communications 2", "Professional Elective 1", "System Administration and Maintenance", "Software Engineering 1"]
rate_per_subject = 1500

print("\nCourses: ")
for i, course in enumerate(courses, 1):
	print(f"{i}. {course}")
course_choice = int(input("Select course (Number): "))
selected_course = courses[course_choice - 1]

print("\nSubjects: ")
for i, subject in enumerate(subjects, 1):
	print(f"{i}. {subject}")

choices = input("Select subjects (1,2,3): ")
indexes = choices.split(",")

selected_subjects = []
for i in indexes:
	selected_subjects.append(subjects[int(i.strip()) - 1])

total_payment = len(selected_subjects) * rate_per_subject

print("\n---------- ENROLLMENT SUMMARY ----------")
print("Name: ", name)
print("Address: ", address)
print("Age: ", age)
print("Course: ", courses[course_choice])
print("Subjects Enrolled: ")
for subject in selected_subjects:
	print("-", subject)
print("Total Payment: ", total_payment)
