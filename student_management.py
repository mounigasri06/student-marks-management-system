student_name = input("enter student name : ")
marks = []
for i in range(1,6):
    mark = int(input(f"enter the marks for subject {i} :"))
    marks.append(mark)

total = sum(marks)
percentage = total/5

print("----student records----")
print ("Name : ",student_name)
print("Marks : ",marks)
print("Total : " , total)
print("percentage : ",percentage,"%")

