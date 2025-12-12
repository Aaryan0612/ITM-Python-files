import pandas as pd
import numpy as np

data = {
    "Model_Name": ["GPT-4", "Claude 3", "Llama 3", "Gemini Pro", "Mistral"],
    "Parameters_Billion": [1760, None, 70, None, 7], # None represents missing data
    "Accuracy_Score": [95.5, 94.8, 89.2, 93.0, 86.5],
    "Is_Open_Source": [False, False, True, False, True]
}
df = pd.DataFrame(data)
print(f"Original DataFrame: \n {df}")

df = df.set_index("Model_Name")
print("\n--- Updated DataFrame (New Index) ---")
print(df.head())

print("\n--- Row at Position 1 (iloc) ---")
print(df.iloc[1])

# --- 2. LOC (Label Name) ---
# "Give me the row for 'Llama 3'"
print("\n--- Row for Llama 3 (loc) ---")
print(df.loc["Llama 3"])

print(df.loc["Gemini Pro", "Accuracy_Score"])

high_accuracy = df["Accuracy_Score"] < 90
print("\n--- Models with Accuracy < 90 ---")
print(df[high_accuracy])