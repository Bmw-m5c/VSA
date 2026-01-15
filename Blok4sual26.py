luget={"a":"1","b":"2","c":"3"}
acar=input("Acar daxil et:")
deyer=input("Deyer daxil et:")
if acar in luget:
    print("Deyer tapildi")
else:
    luget[acar] = deyer

print("Yeni luget:",luget)