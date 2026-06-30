name = input("Enter Student Name: ")
age = int(input("Enter Age: "))
subject = input("Enter Subject: ")
marks = int(input("Enter Marks: "))

percentage = marks

if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 35:
    grade = "C"
else:
    grade = "Fail"

print("\n----- Student Report -----")
print("Name :", name)
print("Age :", age)
print("Subject :", subject)
print("Marks :", marks)
print("Percentage :", percentage, "%")
print("Grade :", grade)