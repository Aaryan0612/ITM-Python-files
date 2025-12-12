# Load this CSV using pd.read_csv("games.csv").
# Fill the missing Sales_Millions with 0 (Assume unknown = no sales data).
# Create a new column "Revenue_Estimate" (Price * Sales).
# Filter to find only RPG games.

import pandas as pd
load_data = pd.read_csv("/Users/aaryan_kuchekar/ITM_python/pandas_mastery/games.csv")
df = pd.DataFrame(load_data)
print(df)
print("---------------------------------------------------------------")
df_filled = df.fillna(value={"Sales_Millions": 0})
print(df_filled)

df_filled["Revenue_Estimate"]= df_filled["Price"]* df_filled["Sales_Millions"]
print("\n--- DataFrame with Revenue Estimate ---")
print(df_filled)

rpg_mask = df_filled["Genre"] == "RPG"
rpg_games = df_filled[rpg_mask]
print("\n--- RPG Games Only ---")
print(rpg_games)

avg_rating = rpg_games["Rating"].mean()
print("-"*30)
print(f"\nAverage Rating: {avg_rating:2f}")