a=int(input("Eded daxil edin: "))
lst=[a]
tpl=(a,)
s={a}
if a in lst:
    print("Listde var") 
elif a in tpl:
    print("Tuplede var")
elif a in s:
    print("Setde var")
else:
    print("Hech birinde yoxdur")