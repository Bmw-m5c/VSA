import pandas as pd

melumat = {
    "Ad": ["Nicat", "Leyla", "Elvin"],
    "Yaş": [18, 20, 19],
    "Şəhər": ["Bakı", "Gəncə", "Sumqayıt"]
}
df = pd.DataFrame(melumat)

print(df)
