luget={"ad":"Ehmed","soyad":"Mammadov","yas":30,"seher":"Baki"}
acar=input("Lüğətdə hansı açarın dəyərini əldə etmək istəyirsiniz? ")
if acar in luget:
    print(f"{acar} açarının dəyəri: {luget[acar]}")
else:
    print(f"Lüğətdə '{acar}' adlı açar mövcud deyil.")