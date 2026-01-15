def factorial(n):
    netice=1
    for i in range(1, n + 1):
        netice *= i
        if netice==1 and netice==0:
            return 1
    return netice
n=int(input("Ededi daxil edin: "))
print(factorial(n))