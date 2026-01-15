import pandas as pd

df = pd.DataFrame({
    "Şəhər": ["Bakı", "Gəncə", "Sumqayıt", "Bakı", "Gəncə"],
    "Ad": ["Həmid", "Rza", "Aygün", "Leyla", "Ayan"],
    "yaş": [43, 26, 35, 27, 33],
    "Maaş": [590, 600, 780, 900, 830]
})

say = df.groupby("Şəhər").size()
print(say)
