import pandas as pd
df = pd.read_csv("expenses.csv")

print(df)
print("\nMonthly Spend")

print(df.groupby("Month")["Amount"].sum())

print("\nCategory Spend")

print(df.groupby("Category")["Amount"].sum())

print("\nTop Expense Categories")

print(
    df.groupby("Category")["Amount"]
      .sum()
      .sort_values(ascending=False)
)