import random
sorular=["2**6+4/8","45878+68542", "1000+410/1"]
sayilar = random.randint(0, 2)
print(sayilar)
print(sorular[sayilar])
cevap=input("cevabı giriniz")

sonuc = str(eval(sorular[sayilar]))

if cevap==sonuc:
    print("cevab doğru")
else:
    print("cevap yanlıs ")