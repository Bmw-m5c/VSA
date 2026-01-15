lst=[]
lst.extend([5,10,15])
lst.extend([20,25,])
print(lst)  # Output: [5, 10, 15, 20, 25]
if 15 in lst:
    print("15 liste daxildir")
else:
    print("15 liste daxil deyil")