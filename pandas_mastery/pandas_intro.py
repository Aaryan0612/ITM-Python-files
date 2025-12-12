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
print("---------------------------------------------------------------")
print(f"1. Head (First 3 rows): \n {df.head(3)}")
print("\n--- 2. Shape (Rows, Columns) ---")
print(f"Shape of DataFrame: {df.shape} ")

print("\n--- 3. Info (The X-Ray) ---")
# Crucial: Tells you data types and if any data is MISSING (Null)
print(df.info())

print("\n--- 4. Describe (Quick Stats) ---")
# Instantly calculates Mean, Min, Max for all NUMERIC columns
print(df.describe())