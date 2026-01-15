cut=[]
tek=[]
for i in range(10):
    sayi=int(input("Sayı giriniz: "))
    if sayi%2==0:
        cut.append(sayi)
    else:
        tek.append(sayi)
print("cut ededler: ",cut)
print("cutlerin cemi: ",sum(cut))
print("tek ededler: ",tek)
print("teklerin cemi: ",sum(tek))