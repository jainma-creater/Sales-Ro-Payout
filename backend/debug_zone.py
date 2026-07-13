import pandas as pd

df = pd.read_excel("input/Disb Data - May'26 System.xlsx", sheet_name="Main Data")
df.columns = [str(col).strip() if isinstance(col, str) else str(col) for col in df.columns]

print("ZONE column unique values:")
print(df["ZONE"].unique())
print(f"\nTotal records: {len(df)}")
print(f"Records with ZONE='HL': {len(df[df['ZONE'].astype(str).str.strip() == 'HL'])}")
print(f"\nZONE value types:")
print(df["ZONE"].dtype)
print(f"Sample ZONE values:")
print(df["ZONE"].head(10))
