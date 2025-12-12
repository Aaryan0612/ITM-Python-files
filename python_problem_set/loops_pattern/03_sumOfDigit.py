num = int(input("Enter a number to find the sum of its digits: "))
sum_of_digits = 0

temp_num = num
while temp_num > 0:
    digit = temp_num % 10
    sum_of_digits += digit
    temp_num //= 10
print(f"The sum of digits in {num} is: {sum_of_digits}")