print("***************************************")

choice = int(input("Select the operation that you want to perform. \n 1. Addition \n 2. Subtraction \n 3. Multiplication \n 4. Division \n User Choice =  "))
no1 = int(input("Enter first number: "))
no2 = int(input("Enter second number: "))
ans = 0

if choice == 1:
    ans = no1 + no2
elif choice == 2:
    ans = no1 - no2
elif choice == 3:
    ans = no1 * no2
elif choice == 4:
    if (no2 > 0):
        ans = no1 / no2
    else:
        print("second number should greater than 0.")
else:
    print("Invalid operation...")

print("As per the selected operation answer is: ", ans)
print("***************************************")