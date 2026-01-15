lst=input("Ededleri bosluqla ayrilmis halda daxil edin: ").split()
for indeks,eded in enumerate(lst):
    print(f"{indeks}: {eded}")
    print("Siyahinin uzunlugu:", len(lst))
    