import numpy as np

inventory = np.array(["sword", "shield", "potion", "Bow", "Map", "Boots"])
selected_indices = [0, 3, 5]
loadout = inventory[selected_indices]
print(f"Selected Loadout Items: {loadout}")
print("---------------------------------------------------------------")
# part 2: np.where() function,It works exactly like If This Then That, but for arrays.

health_points = np.array([100, 45, 75, 20, 90, 10, -10, 45, -5, 0])
cleaned_health = np.where(health_points<0, 0, health_points)

print(f"Original Health Points: {health_points}")
print(f"Cleaned Health Points: {cleaned_health}")
print("---------------------------------------------------------------")

#doing the same using mask:
mask = (cleaned_health < 0) & (cleaned_health < 50)
print(f" Critical status mask: {mask}")
print(f" Health points in critical status: {cleaned_health[mask]}")

#Challenge time:
scores = np.array([15, 105, 0, 88, 120, 0, 45, 92, 0])
valid_scores = np.where(scores > 100, 100, scores)
print(f"Original Scores: \n {scores}")
print(f"Valid Scores:\n {valid_scores}")

#selecting only active players(those with scores > 0)
mask_active = valid_scores > 0
active_players_scores = valid_scores[mask_active]
print(f"Active Players' Scores: \n {active_players_scores}")

average_score = np.mean(active_players_scores)
print(f"Average Score of Active Players: {average_score}")  

