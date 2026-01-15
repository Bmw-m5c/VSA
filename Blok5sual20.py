import pandas as pd

df = pd.DataFrame(columns=["telebe", "fenn", "bal"])

df.loc[len(df)] = ["Ramin", "İKT", 89]
df.loc[len(df)] = ["Leyla", "Tarix", 74]
df.loc[len(df)] = ["Nicat", 19, "Sumqayıt"]  # şəkildə belədir

print(df)
