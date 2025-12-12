import pandas as pd
import numpy as np

data = {
    "Model_Name": ["GPT-4", "Claude 3", "Llama 3", "Gemini Pro", "Mistral"],
    "Parameters_Billion": [1760, None, 70, None, 7], # None represents missing data
    "Accuracy_Score": [95.5, 94.8, 89.2, 93.0, 86.5],
    "Is_Open_Source": [False, False, True, False, True]
}

df = pd.DataFrame(data)
df = df.set_index("Model_Name")
print(f"\n--- Updated DataFrame (New Index) ---: \n {df}")
print("---------------------------------------------------------------")
print("--- 1. The Damage Report ---")
print(df.isnull().sum())

print("\n--- 2. The Nuclear Option (Drop) ---")
print(f"Dropping rows with ANY missing data:\n {df.dropna()}")

avg_params = df["Parameters_Billion"].mean()
print(f"\nAverage Parameters (Billion): {avg_params}")

df_filled = df.fillna(value={"Parameters_Billion": avg_params})
print(df_filled)

df_filled["Efficiency"] = df_filled["Parameters_Billion"] / df_filled["Accuracy_Score"]
print("\n--- DataFrame with New Feature ---")
print(df_filled)

df_filled["Open_Source_Binary"] = df_filled["Is_Open_Source"].apply(lambda x: 1 if x else 0)

print("\n--- Ready for AI Training ---")
# .reset_index() moves the Index back into the Columns list
print(df_filled.reset_index()[["Model_Name", "Efficiency", "Open_Source_Binary"]])