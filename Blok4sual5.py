ededler=(input("Ededler daxil edin: ")).split()
cutler=[]
for i in ededler:
    if int(i)%2==0:
        cutler.append(i)
print("Cut ededler:",cutler)