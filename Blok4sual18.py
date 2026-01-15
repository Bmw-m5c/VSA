ededler=[]
for i in range(5):
    eded=int(input(f"{i+1}-ci ededi daxil edin: "))
    ededler.append(eded)
tpl=tuple(ededler)

print('10-dan boyuk ededler asagida qeyd olunub:')
for eded in tpl:
    if eded>10:
        print("10-dan boyuk ededler:",eded)