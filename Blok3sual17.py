saat=int(input("0-23 arasi saat daxil edin: "))
if 6<=saat<12:
    print("Sabah")  
elif 12<=saat<18:
    print("Gunortan sonra")
elif 18<=saat<22:
    print("Axsam")
elif 22<=saat<24 or 0<=saat<6:
    print("Gecə")