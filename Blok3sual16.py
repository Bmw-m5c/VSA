a=int(input("Eded daxil edin: "))
b=int(input("Eded daxil edin: "))
c=int(input("Eded daxil edin: "))
en_boyuk= a
if b>en_boyuk:
    en_boyuk=b
if c>en_boyuk:
    en_boyuk=c
en_kicik=a
if b<en_kicik:
    en_kicik=b
if c<en_kicik:
    en_kicik=c
print("En boyuk eded:",en_boyuk)
print("En kicik eded:",en_kicik)
print("ferq:",en_boyuk-en_kicik)