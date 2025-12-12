# total_steps = 0

# while True:
#     steps = int(input("Enter steps walked this hour: "))
#     total_steps += steps
#     if total_steps >= 10000:
#         print("Congratulations! You've reached your goal with", total_steps, "steps.")
#         break
#     print("Running total:", total_steps)

# Fitness Tracker: Step Goal Monitor

goal = 10000
total_steps = 0

print("=== Step Goal Tracker ===")
print(f"Your daily goal: {goal} steps\n")

hour = 1

while True:
    steps = int(input(f"Enter steps walked in hour {hour}: "))
    if steps < 0:
        print("Invalid entry! Steps cannot be negative.")
        continue

    total_steps += steps
    print(f"Total steps so far: {total_steps}")

    if total_steps >= goal:
        print("\n🎉 Congratulations! You've reached your daily goal of 10,000 steps!")
        break  # stop once goal is reached

    hour += 1  # move to next hour
