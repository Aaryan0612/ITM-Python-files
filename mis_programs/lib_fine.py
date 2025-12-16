'''
create a program that calcualtes the total fine for a overdue library book.
1. use a for loop to process 5 books.
2. ask the number of days late for each.
3. use continue if a book is returned on time (0 days late).
4. fine ₹2 per day
display total fine at the end
'''
print("Library fine calculator: ")
total_fine = 0

books = ["Book 1", "Book 2", "Book 3", "Book 4", "Book 5"]
for book in books:
    days_late = int(input(f"Enter the number of days {book} is late: "))
    
    if days_late == 0:
        continue
    
    fine = days_late * 2
    total_fine += fine
    print(f"Fine for {book}: ₹{fine}")

print("Total fine for all overdue books: ₹", total_fine)
