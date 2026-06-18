student_Name=str(input("enter name:"))
number_subjects=int(input("enter no of subjects:"))
english_marks=int(input("enter english marks:"))
maths_marks=int(input("enter maths marks:"))
science_marks=int(input("enter science marks:"))

#calculation of total marks

Total=english_marks+maths_marks+science_marks
print("tota_marks:",Total)
Average=Total/number_subjects
print("avg_marks:",Average)

#calculating average and displaying grades

if Average>=90:
    Grade="A+"
elif Average>=80:
    Grade="A"
elif Average>=70:
    Grade="B+"
elif Average>=60:
    Grade="C"
else:
    Grade="F"
if english_marks<35 or maths_marks<35 or science_marks<35:
    Result="Fail"
else:
    Result="Pass"

#high and lowest_marks

highest=max(english_marks,science_marks,maths_marks)
print("high_marks:",highest)
lowest=min(english_marks,science_marks,maths_marks)
print("low_marks:",lowest)

#Report

print("\n---------------------")
print("Student Report")
print("--------------------------")
print("Student Name:", student_Name)
print("Number of Subjects:", number_subjects)
print("Grade:", Grade)
print("Result:", Result)
print("total_Marks:", Total)
print("avg_marks:", Average)
print("High_Marks:", highest)
print("low_Marks:", lowest)
print("-------------------------")

