num = int(input("Enter a number to count digits: "))
count = 0
temp_num = num

if temp_num == 0:
    count = 1 
else:
    while temp_num > 0:
        temp_num //= 10
        count += 1

print(f"Total digits in {num}: {count}")

