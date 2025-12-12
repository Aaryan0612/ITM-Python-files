n = int(input("Enter number of Fibonacci terms: "))
a, b = 0, 1

print("Fibonacci Series:", end=" ")
if n >= 1:
    print(a, end=" ")
if n >= 2:
    print(b, end=" ")

for _ in range(3, n + 1):
    next_term = a + b
    print(next_term, end=" ")
    # Update for next iteration
    a, b = b, next_term
print() # New line at the end