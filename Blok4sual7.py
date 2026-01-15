siyahi=[]
for i in range(5):
    n=int(input("Eded daxil edin: "))
    siyahi.append(n)
    print("Daxil edilen ededler:", siyahi)
for eded in siyahi:
    if eded>10:
        print("Bu eded 10-dan boyukdur:", eded)
        break