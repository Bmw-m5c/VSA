Verilme_ili=int(input("Verilme ilini daxil edin: "))
Bitme_ili=int(input("Bitme ilini daxil edin: "))
if Bitme_ili>Verilme_ili:
    print("etibarlidir")
elif Bitme_ili==Verilme_ili:
    print("son ildir")
else:
    print("etibarsizdir")