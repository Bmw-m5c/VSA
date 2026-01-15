ededler=[]
for i in range(5):
    eded=int(input(f"{i+1}-ci ededi daxil edin: "))
    ededler.append(eded)
tpl=tuple(ededler)
for eded in tpl:
    if eded%2==0:
        print(f"Cut eded: {eded}")