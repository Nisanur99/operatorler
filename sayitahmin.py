import random
sayi=random.randint(1,100)
#print(sayi)
sayac=0
while 3==3 and "inci"=="inci":
    tahmin=int(input("Sayıyı Tahmin Ediniz"))
    sayac+=1
    if tahmin>sayi:
        print("sayıyı küçültün pls")
    elif tahmin<sayi:
        print("sayıyı büyütün")
    else:
       print("afrn doğru bildiniz")
       print(sayac,"denemede buldunuz")