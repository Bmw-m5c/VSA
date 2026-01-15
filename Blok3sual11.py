n=int(input("Enter a number: "))
cem=0
say=0
for i in range(1,n+1):
    cem+=i
    say+=1
ortalama=cem/say
print("Sum:",cem)
print("orta:",ortalama)