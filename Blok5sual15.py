from datetime import date
gun=int(input("Dogum gununuzu giriniz: "))
ay=int(input("Dogum ayinizi giriniz: "))
bugun=date.today()
dogum_tarixi=date(bugun.year,ay,gun)
if dogum_tarixi<bugun:
    dogum_tarixi=date(bugun.year+1,ay,gun)
    
print("Dogum gununuze kalan gun sayisi:",(dogum_tarixi-bugun).days)