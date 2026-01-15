def cem_ve_ferq(a,b):
    cem = a + b
    ferq = a - b
    return cem, ferq
a=int(input("Eded daxil edin: "))
b=int(input("Eded daxil edin: "))
cem, ferq = cem_ve_ferq(a,b)
print("Cem:", cem)
print("Ferq:", ferq)