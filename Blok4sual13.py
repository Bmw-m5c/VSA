lst=[10,20,30,40,50]
sonuncu_eded=lst.pop()
print(lst)
if sonuncu_eded>20:
    print(f"{sonuncu_eded}-Boyuk element cixarildi")
else:
    print(f"{sonuncu_eded} Boyuk elemen silinmedi")