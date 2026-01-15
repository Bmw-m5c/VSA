ededler=[]
for i in range(5):
    eded=int(input(f"{i+1}-ci ededi daxil edin: "))
    ededler.append(eded)
    
ucuncu_eded=ededler.pop(2)

print("Daxil edilen ededler:", ededler)
print("Cixarilan 3-cu eded:", ucuncu_eded)

if ucuncu_eded %2==0:
    print(f"{ucuncu_eded} cut ededdir.")
else:
    print(f"{ucuncu_eded} tek ededdir.")