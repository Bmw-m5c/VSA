a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

cem = a + b + c

if cem > 100:
    print(cem ** 2)
elif 50 <= cem <= 100:
    print(cem)
else:
    print(cem ** 3)
