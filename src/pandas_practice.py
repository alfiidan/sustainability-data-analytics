import pandas as pd

# 1. Create an example dataset
data = {
    "Country": ["Germany", "France", "Spain", "Poland"],
    "GDP": [1000, 900, 700, 500],
    "GHG_Emissions": [400, 350, 300, 450]
}

# 2. Create a DataFrame
df = pd.DataFrame(data)

print("ORIGINAL DATA:")
print(df)

# 3. Select one column
print("\nGDP:")
print(df["GDP"])

# 4. Select one country
print("\nGERMANY:")
print(df[df["Country"] == "Germany"])

# 5. Filter countries with emissions above 350
print("\nCOUNTRIES WITH EMISSIONS ABOVE 350:")
print(df[df["GHG_Emissions"] > 350])

# 6. Calculate emissions intensity
df["Emissions_Intensity"] = df["GHG_Emissions"] / df["GDP"]

print("\nDATA WITH EMISSIONS INTENSITY:")
print(df)

import pandas as pd

# 1. Create an example dataset
data = {
    "Country": ["Germany", "France", "Spain", "Poland", "Italy"],
    "GDP": [1000, 900, 700, 500, 800],
    "GHG_Emissions": [400, 350, 300, 450, 320]
}

# 2. Create a DataFrame
df = pd.DataFrame(data)

print("ORIGINAL DATA:")
print(df)

# 3. Select one column
print("\nGDP:")
print(df["GDP"])

# 4. Select one country
print("\nGERMANY:")
print(df[df["Country"] == "Germany"])

# 5. Filter countries with emissions above 350
print("\nCOUNTRIES WITH EMISSIONS ABOVE 350:")
print(df[df["GHG_Emissions"] > 350])

# 6. Calculate emissions intensity
df["Emissions_Intensity"] = df["GHG_Emissions"] / df["GDP"]

print("\nDATA WITH EMISSIONS INTENSITY:")
print(df)