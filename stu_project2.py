number_students=int(input("enter no of students:"))
top_score=0
top_student=""
for i in range(1,number_students+1):
    print("\nStudent", i)
    student_Name=str(input("enter name:"))
    english_marks=int(input("enter english marks:"))
    maths_marks=int(input("enter maths marks:"))
    science_marks=int(input("enter science marks:"))
    Total=english_marks+maths_marks+science_marks
    if Total>top_score:
        top_score = Total
        top_student = student_Name

print("\nTop Student:", top_student)
print("Highest Score:", top_score)