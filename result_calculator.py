name = input("Enter your Name: ")
Math = int(input("Enter your Mathematics marks: "))
Electrical = int(input("Enter your Electrical marks: "))
Python = int(input("Enter your Python marks: "))
English = int(input("Enter your English marks: "))
ESP = int(input("Enter your Esp marks: "))

total = Math+Electrical+Python+English+ESP
percentage = total/5
if percentage >= 90:
    grade = "O"
elif percentage >= 80 and percentage < 90:
    grade = "A+"
elif percentage >=70 and percentage < 80:
    grade = "A"
elif percentage >=60 and percentage < 70:
    grade = "B+"
elif percentage >=50 and percentage < 60:
    grade = "B"
elif percentage >=40 and percentage < 50:
    grade = "C"
else:
    grade = "F"
print("Name:", name)
print("Total:", total)
print("Percentage: %.2f" %percentage)
print ("Student Grade is :", grade)
if Math < 40 or Electrical < 40 or Python < 40 or English < 40 or ESP < 40:
    print(" Status : Fail")
else: 
    print(" Status : Pass")

