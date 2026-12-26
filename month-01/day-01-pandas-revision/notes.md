# Day 1 — Pandas Revision (26 Dec 2026)

## Logic I understood today
- A DataFrame is like an Excel table: rows are records, columns are details (name, age, city).
- `df["age"] > 25` checks every record and gives True/False for each row.
- `df[condition]` keeps only the True records — like SQL `WHERE age > 25`.
- `>` means strictly greater (age 25 is False). `>=` includes 25.
- Two conditions need separate brackets: `df[(condition1) & (condition2)]`.
  Without brackets Pandas gets confused and throws an error.

## Syntax to remember
```python
df["column"]                          # one column
df[["name", "age"]]                   # two columns
df[df["age"] > 25]                    # filter records
df[(df["age"] >= 25) & (df["city"] == "Hyderabad")]
df.isnull().sum()                     # missing values count
df.groupby("city")["salary"].mean()   # city-wise average salary
df.sort_values("salary", ascending=False)
```

## Practice done
- Explained what `df[df["age"] > 25]` does ✅
- Wrote the age + city filter (fixed brackets) ✅
- Pending: city-wise average salary code
