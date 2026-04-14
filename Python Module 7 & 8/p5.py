file = open("studentname.txt", "r")

total_tuition = 0
count = 0

while True:
    name = file.readline().strip()

    if name == "":
        break

    district = file.readline().strip()
    credits = int(file.readline())

    if district == "I":
        cost = 250
    else:
        cost = 500

    tuition = credits * cost

    print(name, credits, tuition)

    total_tuition += tuition
    count += 1

file.close()

print("Total tuition:", total_tuition)
print("Number of students:", count)
