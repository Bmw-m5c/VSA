set1= {1,2,3,4,}
set2= {5,6,7,8,9}

setlerin_birlesmesi=set1.union(set2)
print(setlerin_birlesmesi)

print("3den boyuk elementler:")
for eded in setlerin_birlesmesi:
    if eded>3:
        print(eded)
