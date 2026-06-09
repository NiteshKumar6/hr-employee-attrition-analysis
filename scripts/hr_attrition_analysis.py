import pandas as pd

df = pd.read_csv("../data/employee_attrition_data.csv")
df["attrition_flag"] = (df["attrition"] == "Yes").astype(int)
print("Overall Attrition Rate:", round(df["attrition_flag"].mean() * 100, 2), "%")
print("\nAttrition by Department")
print(df.groupby("department")["attrition_flag"].mean().sort_values(ascending=False) * 100)
print("\nAttrition by Overtime")
print(df.groupby("overtime")["attrition_flag"].mean() * 100)
