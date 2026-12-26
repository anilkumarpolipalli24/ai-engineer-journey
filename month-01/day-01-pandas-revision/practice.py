"""Day 1 - Pandas revision practice (26 Dec 2026)."""
import pandas as pd

data = {
    "name": ["Anil", "Ravi", "Sneha", "Kiran", "Divya"],
    "age": [24, 30, 25, 28, 22],
    "city": ["Bengaluru", "Hyderabad", "Hyderabad", "Bengaluru", "Hyderabad"],
    "salary": [40000, 65000, 55000, 70000, 38000],
}
df = pd.DataFrame(data)

print("First records:")
print(df.head())

print("\nAge > 25 records:")
print(df[df["age"] > 25])

print("\nAge >= 25 and city = Hyderabad:")
print(df[(df["age"] >= 25) & (df["city"] == "Hyderabad")])

print("\nMissing values:")
print(df.isnull().sum())

print("\nCity-wise average salary:")
print(df.groupby("city")["salary"].mean())

print("\nSorted by salary (high to low):")
print(df.sort_values("salary", ascending=False))
