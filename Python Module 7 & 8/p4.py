file = open("orderprice.txt", "r")

total = 0
count = 0

while True:
    item = file.readline().strip()

    if item == "":
        break

    quantity = int(file.readline())
    price = float(file.readline())

    extended = quantity * price

    print(item, quantity, price, extended)

    total += extended
    count += 1

file.close()

average = total / count

print("Total:", total)
print("Orders:", count)
print("Average:", average)
