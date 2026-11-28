import pandas as pd

# Create a small example dataset
data = {
    "Country": ["Germany", "France", "Spain"],
    "GDP": [1000, 900, 700],
    "GHG_Emissions": [400, 350, 300]
}

# Convert the data into a table
df = pd.DataFrame(data)

# Display the table
print(df)