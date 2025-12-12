money = int(input("Enter the amount of money you have: "))

if money >= 10000 and money < 50000:
    print("You can buy an entry level laptop.")

elif money >= 100000:
    print("You can buy a high-end laptop.")
else:
    print("You might want to save more for a laptop.")
