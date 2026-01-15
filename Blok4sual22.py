lst=[2,3,4]
tpl=(5,6,7)
lst.append(8)
print("List-ə element daxil edildi:", lst)
try:
    tpl.append(9)
except:
    print("ERROR-->Tuple-ə element əlavə etmək mümkün deyil!")