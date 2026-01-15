def maksimum(a,b,c):
    maksimum = a
    if b > maksimum:
        maksimum = b
    if c > maksimum:
        maksimum = c
    return maksimum
a = float(input("Birinci ededi daxil edin: "))
b = float(input("Ikinci ededi daxil edin: "))
c = float(input("Ucuncu ededi daxil edin: "))
max_eded = maksimum(a,b,c)
print("En boyuk eded:", max_eded)


