luget={}
for i in range(3):
    acar=input(f"{i+1}-ci açarı daxil edin: ")
    deyer=input(f"{i+1}-ci açarın dəyərini daxil edin: ")
    luget[acar]=deyer
print("Yaradılmış lüğət:", luget)
for acar, deyer in luget.items():
    print(acar,":", deyer)  