marks = int(input("Enter the marks of tha student : "))
if marks <= 100 and marks >= 90:
    grade = "A+"
elif marks < 90 and marks >= 80:
    grade = "A"
elif marks < 80 and marks >= 70:
    grade = "B" 
elif marks < 70 and marks >= 60:
    grade = "C"
elif marks < 60 and marks >= 45:
    grade = "D"

else:
    grade = "fail"
print(f"The grade of the student is : {grade}") 
