import numpy as np

data = np.random.randint(0, 100, size=(6,6))
print(data)
print("---------------------------------------------------------------")
filter_data = np.where(data <= 5, 0, data)
print(f"Filtered data: \n {filter_data}")
print("---------------------------------------------------------------")

global_max = np.max(filter_data)
normalized_data = filter_data / global_max
print(f"Normalized Data(0-1): \n {np.round(normalized_data,2)}")

left_team = normalized_data[:, 0:3]
right_team = normalized_data[:, 3:6]
print(f"Left Team Data: \n {left_team.shape}")
print(f"Right Team Data: \n {right_team.shape}")

left_score = np.sum(left_team)
right_score = np.sum(right_team)

print("-" * 30)
print(f"Left Team Total Danger: {left_score:.2f}")
print(f"Right Team Total Danger: {right_score:.2f}")
if left_score > right_score:
    print("RESULT: The LEFT side is more dangerous!")
else:
    print("RESULT: The RIGHT side is more dangerous!")