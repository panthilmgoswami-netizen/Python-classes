#asking the user to enter their marks in different subject
math=int(input("Enter your marks in maths: "))
english=int(input("Enter your marks in english: "))
science=int(input("Enter your marks in science: "))
hindi=int(input("Enter your marks in hindi: "))
sum=math+english+science+hindi
print("The sum of your marks is: ", sum)
#taking out the student's percentage
perc=(sum/4)*100
print("The percentage of your marks is: ", perc)

