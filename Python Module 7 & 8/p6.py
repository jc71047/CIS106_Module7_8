answer = input("Do you want to enter student data? (Yes/No): ")

count = 0

while answer.lower() == "yes":

    name = input("Enter last name: ")
    exam1 = float(input("Enter exam score 1: "))
    exam2 = float(input("Enter exam score 2: "))

    average = (exam1 + exam2) / 2

    print(name, "Average:", average)

    count += 1

    answer = input("Do you want to enter another student? (Yes/No): ")

print("Number of students entered:", count)
