lst=[3,6,8,14,54,65,21]
a=int(input("Cixarmaq istediyiniz ededi daxil edin: "))
if a in lst:
    lst.remove(a)
    print(f"{a} ededi siyahidan cixardildi.")
    print("Yenilenmis siyahi:", lst)
else:
    print(f"{a} ededi siyahida tapilmadi.")