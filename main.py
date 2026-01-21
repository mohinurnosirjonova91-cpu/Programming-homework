#  Mavzu:Chiziqli masalalar
#  Vazifa

# 1-misol
# a=int(input("son: "))
# b=int(input("son: "))
# print(a+b)

# 2-misol
# a=int(input("son: "))
# b=int(input("son: "))
# print(a*b)

# 3-misol
# a=int(input("son: "))
# b=7
# print(a%b)

#4-misol 
# a=int(input("son kiriting: "))
# b=""
# c=""
# if a>10 and a<100:
#     b=str(a%10)
#     c=str(a//10)
#     print(int(b+c))
# else:
#     print("2 xonali son kiriting")


# 5-misol
# a=float(input("a kesma: "))
# b=float(input("b kesma: "))
# natija = a // b 
# ("B kesma A kesmaga", int(natija), "marta joylashadi.")

# 6-misol
# ism=input("Ismingizni kriting:")
# print("Salom",ism)

# # 7-misol
# a=input("Ismingizni kriting: ")
# print("a"+ a + "a")


# 8-misol
# soz=input("sozni kriting:")
# print(soz+"siz")

# 9-misol
# bino = int(input("bino sonini kiriting: "))
# qavat = int(input("qavat sonini kiriting: "))
# xona = int(input("xona sonini kiriting: "))
# parta = int(input("parta sonini kiriting: "))
# print(bino*qavat*xona*parta)

# 10-misol
# a=int(input("son: "))
# print(a**2)

# 11-misol
# kvadrat=int(input("son kriting: "))
# print(4*kvadrat)
# print(kvadrat*kvadrat)

# 12-misol
# r = int(input("radiusni kiriting: "))
# pi = 3.14
# l = 2*pi*r
# d = 2*r
# s = pi*r**2
# print(f"uzunligi: {l}")
# print(f"diametri: {d}")
# print(f"yuzi: {s}")

# 13-misol
# import math
# gradus = float(input("Gradusni kiriting: "))
# radian = gradus * math.pi / 180
# print("Radianga teng:", radian)

# 14-misol
# L = float(input("Kilometrni kiriting: "))
# santimetr = L * 100000      
# millimetr = L * 1000000    
# kilometr = L               
# print("Santimetr:", santimetr)
# print("Millimetr:", millimetr)
# print("Kilometr:", kilometr)

# 15-mmisol
# son = int(input("Uch xonali sonni kiriting: "))
# yuzlik = son // 100
# onlik = (son // 10) % 10
# birlik = son % 10
# yuzlik -= 1
# onlik -= 1
# birlik -= 1
# natija = yuzlik * 100 + onlik * 10 + birlik
# print("Raqamlari 1 taga kamaygan yangi son:", natija)


# 16-misol
# a=int(input("sonni yozing:" ))
# b=int(input("sonni yozing:" ))
# a,b=b,a
# print(a,b)

# 17-misol
# a=int(input("sonni yozing:" ))
# b=int(input("sonni yozing:" ))
# c=int(input("sonni yozing:" ))
# a,b,c=c,a,b
# print(a,b,c)

# 18-misol
# Ax = float(input("A nuqtaning x koordinatasi: "))
# Ay = float(input("A nuqtaning y koordinatasi: "))
# Bx = float(input("B nuqtaning x koordinatasi: "))
# By = float(input("B nuqtaning y koordinatasi: "))
# Cx = float(input("C nuqtaning x koordinatasi: "))
# Cy = float(input("C nuqtaning y koordinatasi: "))
# AB = math.sqrt((Bx - Ax)**2 + (By - Ay)**2)
# AC = math.sqrt((Cx - Ax)**2 + (Cy - Ay)**2)
# BC = math.sqrt((Cx - Bx)**2 + (Cy - By)**2)
# print("AB kesma uzunligi:", AB)
# print("AC kesma uzunligi:", AC)
# print("BC kesma uzunligi:", BC)




# Mavzu:Integer
# Vazifa

# 1-misol  
# m = int(input("Raqam kiriting: "))
# sm = m * 100  
# print("Santimetrdagi qiymati =", sm)

# 2-misol
# t=int(input("Raqam kiriting: "))
# kg=t*1000
# print("Klagrammdagi qiymati=",kg)

# 3-misol
# kb = int(input("Kilobayt yozing: "))
# bayt = kb * 1024     
# print("Baytlarda =", bayt)

# 4-misol
# a=int(input("son kiriting: "))
# b=int(input("son kiriting: "))
# k=a//b
# print(k)

# 5-misol
# a=int(input("son kiriting: "))
# b=int(input("son kiriting: "))
# m=a//b
# q=a%b
# print("b kesma a kesmaga ", m,"marta joylashadi.")
# print("Joylashmay qolgan=", q)

# 6-misol
# son = int(input("Ikki xonali son kiriting: "))
# onlik = son // 10
# birlik = son % 10
# print("O'nliklar xonasi:", onlik)
# print("Birlar xonasi:", birlik)

# 7-misol
# son = int(input("Ikki xonali son kiriting: "))
# onlik = son // 10
# birlik = son % 10
# yigindi = onlik + birlik
# print("Raqamlar yig'indisi =", yigindi)

# 8-misol
# son=int(input("Ikki xonali son kiriting: "))
# onlik = son // 10
# birlik = son % 10
# yangi_son = birlik * 10 + onlik
# print("Raqamlar o‘rnini almashtirgandagi son =", yangi_son)

# 9-misol
# son=int(input("Uch xonali son yozing: "))
# yuzlik=son//100
# print("Yuzlar xonasidagi raqam=",yuzlik)

# 10-misol
# son=int(input("Uch xonali son kiriting: "))
# birlik=son%10
# onlik=son//10
# print("birlik xonasidagi son=", birlik)
# print("onlik xonasidagi son=", onlik)

# 11-misol
# son=int(input("Uch xonali son kiriting: "))
# yuzlik=son//100
# onlik=(son//10)% 10
# birlik=son%10
# yigindi = yuzlik+ onlik + birlik
# print("Raqamlar yig'indisi =", yigindi)

# 12-misol
# son=int(input("Uch xonali son kiriting: "))
# yuzlik = son // 100
# onlik = (son // 10) % 10
# birlik = son % 10
# teskari = birlik * 100 + onlik * 10 + yuzlik
# print("Teskari tartibdagi son =", teskari)

# 13-misol
# son = int(input("Uch xonali son kiriting: "))
# yuzlik = son // 100
# onlik = (son // 10) % 10
# birlik = son % 10
# yangi_son = onlik * 100 + birlik * 10 + yuzlik
# print("Hosil bo'lgan yangi son =", yangi_son)

# 14-misol
# son = int(input("Uch xonali son kiriting: "))
# birlik = son % 10          
# qolgan = son // 10       
# yangi_son = birlik * 100 + qolgan
# print("Hosil bo'lgan yangi son =", yangi_son)

# 15-misol
# son = int(input("Uch xonali son kiriting: "))
# yuzlik = son // 100          
# onlik = (son // 10) % 10     
# birlik = son % 10           
# yangi_son = onlik * 100 + yuzlik * 10 + birlik
# print("Hosil bo'lgan yangi son =", yangi_son)

# 16-misol
# son=int(input("Uch xonali son kiriting: "))
# yuzlik=son//100
# onlik=(son//10)%10
# birlik=son%10
# yangi_son=yuzlik*100+birlik*10+onlik
# print("Hosil bolgan yangi son=",yangi_son)

# 17-misol
# a=int(input(" 999 dan katta son kiriting: "))
# yuzlik= (a % 1000) // 100
# print("Yuzliklar xonasidagi raqam:", yuzlik)

# 18-misol
# a= int(input("999 dan katta son kiriting: "))
# minglik = (a % 10000) // 1000
# print("Mingliklar xonasidagi raqam:", minglik)




# Mavzu:Boolean
# Vazifa

# 1-misol
# a= int(input("sonini kiriting: "))
# if a > 0:
#     print(" a soni musbat")
# else:
#     print("a soni musbat emas")

# 2-misol
# a=int(input(" a sonini kiriting: "))
# if a%2:
#     print("a soni toq")
# else:
#     print(" a soni toq emas")

# 3-misol
# son = int(input("Sonni kiriting: "))
# if son % 2 == 0:
#     print("juft")
# else:
#     print("toq")

# 4-misol
# a=int(input("son yozing: "))
# b=int(input("son yozing: "))
# if a>2 and b>=3:
#     print("Jumla rost")
# else:
#     print("Jumla yolgon")

# 5-misol
# a=int(input(" sonni kiriting: "))
# b=int(input(" sonni kiriting: "))
# if a>=0 or b<-2:
#     print("rost")
# else:
#     print("yolgon")

# 6-misol
# a=int(input(" sonni yozing: "))
# b=int(input(" sonni kiriting: "))
# c=int(input(" sonni kiriting: "))
# if a<=b<=c:
#     print("rost")
# else:
#     print("yolgon")

# 7-misol
# a=int(input(" sonni yozing: "))
# b=int(input(" sonni kiriting: "))
# c=int(input(" sonni kiriting: "))
# if (a<=b<=c) or(c<=b<=a):
#     print("rost")
# else:
#     print("yolgon")

# 8-misol
# a= int(input("A sonini kiriting: "))
# b= int(input("B sonini kiriting: "))
# if a % 2 == 1 and b % 2 == 1:
#     print("toq ")
# else:
#     print("toq emas")

# 9-misol
# a=int(input("sonni kiriting: "))
# b=int(input("sonni kiriting:"))
# if a % 2==1 or  b% 2 ==1:
#     print("toq")
# else:
#     print("toq emas")

# 10-misol
# a= int(input("A sonini kiriting: "))
# b= int(input("B sonini kiriting: "))
# if (a % 2 == 1 and b % 2 == 0) or (a% 2 == 0 and b % 2 == 1):
#     print("rost")
# else:
#     print("yolgon")

# 11-misol
# a=int(input(" son kiriting: "))
# b=int(input(" son kiriting: "))
# if a % 2 == b % 2:
#     print("rost")
# else:
#     print("yolg'on")

# 12-misol
# a=int(input(" sonni kiriting: "))
# b=int(input(" sonni kiriting: "))
# c=int(input(" sonni kiriting: "))
# if a > 0 and b > 0 and c > 0:
#     print("rost")
# else:
#     print("yolgon")

# 13-misol
# a = int(input("a sonini kiriting: "))
# b = int(input("b sonini kiriting: "))
# c = int(input("c sonini kiriting: "))
# if a > 0 or b > 0 or c > 0:
#     print("rost")
# else:
#     print("yolgon")

# 14-misol
# a = int(input("a sonini kiriting: "))
# b = int(input("b sonini kiriting: "))
# c = int(input("c sonini kiriting: "))
# if a < 0 or b < 0 or c < 0:
#      print("rost")
# else:
#     print("yolgon")

# 15-misol
# a=int(input("sonni kiriting: "))
# b=int(input("sonni kiriting: "))
# c=int(input("sonni kiriting: "))
# musbat_sonlar = 0
# if a > 0:
#     musbat_sonlar += 1
# if b > 0:
#     musbat_sonlar += 1
# if c > 0:
#     musbat_sonlar += 1
# if musbat_sonlar == 2:
#     print("rost")
# else:
#     print("yolgon")

# 16-misol
# son = int(input("Sonni kiriting: "))
# if 10 <= son <= 99 and son % 2 == 0:
#     print("Jumla rost")
# else:
#     print("Jumla yolg'on")

# 17-misol
# a=int(input("Musbat butun sonni kiriting: "))
# if 100 <= a <= 999 and a % 2 == 1:
#     print("rost: ")
# else:
#     print("Yolg'on:")

# 18-misol
# a = int(input("a sonini kiriting: "))
# b = int(input("b sonini kiriting: "))
# c = int(input("c sonini kiriting: "))
# if a == b or a == c or b == c:
#     print("Rost: kamida ikkita son teng")
# else:
#     print("Yolg'on: hammasi turli")

# 19-misol
# a=int(input("a sonni kiriting: "))
# b=int(input("b sonni kiriting: "))
# c=int(input("c sonni kiriting: "))
# if a+b == 0 or a+c== 0 or b+c == 0:
#     print("Rost: ")
# else:
#     print("Yolgon: ")

# 20-misol
# n=int(input("uch xonali son yozing: "))
# yuzlik = n // 100
# onlik = (n // 10) % 10
# birlik = n % 10
# if 100 <= n <= 999 and yuzlik != onlik and yuzlik != birlik and onlik != birlik:
#     print("Rost: raqamlarning hammasi har xil")
# else:
#     print("Yolg'on: shart bajarilmadi")

# 21-misol
# n = int(input("Uch xonali son kiriting: "))
# yuzlik = n // 100
# onlik = (n // 10) % 10
# birlik = n % 10
# if 100 <= n <= 999 and yuzlik < onlik and onlik < birlik:
#     print("Rost: raqamlar ketma-ket o‘suvchi")
# else:
#     print("Yolg'on: shart bajarilmadi")

# 22-misol 
# n=int(input("Uch xonali son kiriting: "))
# yuzlik=n//100
# onlik= (n//10)%10
# birlik=n%10
# if 100<= n<= 999 and (( yuzlik< onlik and onlik <birlik) or ( yuzlik > onlik and onlik > birlik )):
#     print ("Rost:")
# else:
#     print("Yolgon: ")

# 23-misol
# n=int(input("Uch xonali son kiriting: "))
# s= str (n)
# if s== s[ :: -1]:
#     print(True)
# else:
#     print(False)

# 24-misol
# A = int(input("sonni yozing:"))
# B = int(input("sonni yozing: "))
# C = int(input("sonni yozing: "))
# D = B*B - 4*A*C
# if D >= 0:
#     print(True)
# else:
#     print(False)

# 25-misol
# x=int(input("Sonni kiriting: "))
# y=int(input("Sonni kiriting: "))
# if x < 0 and y > 0:
#     print(True)
# else:
#     print(False)

# 26-misol
# x = int(input("Sonni kiriting: "))
# y = int(input("Sonni kiriting: "))
# if x > 0 and y < 0:
#     print(True)
# else:
#     print(False)   

# 27-misol
# x = int(input())
# y = int(input())
# if x < 0 and (y > 0 or y < 0):
#     print(True)
# else:
#     print(False)

# 28-misol
# x = int(input("sonni kiriting: "))
# y = int(input("sonni kiriting: "))
# if (x > 0 and y > 0) or (x < 0 and y < 0):
#     print(True)
# else:
#     print(False)

# 29-misol
# x = int(input("sonni yozing: "))
# y = int(input("sonni yozing: "))
# x1 = int(input("sonni yozing: "))
# y1 = int(input("sonni yozing: "))
# x2 = int(input("sonni yozing: "))
# y2 = int(input("sonni yozing: "))
# if x > x1 and x < x2 and y < y1 and y > y2:
#     print(True)
# else:
#     print(False)

# 30-misol
# a=int(input("son: "))
# b=int(input("son: "))
# c=int(input("son: "))
# if a == b or a == c or b == c:
#     print("Rost: tomonlari teng")
# else:
#     print("Yolgon: tomonlar teng emas")

# 31-misol
# a=int(input("son: "))
# b=int(input("son: "))
# c=int(input("son: "))
# if a == b or a == c or b == c:
#     print("Rost: yonlari teng")
# else:
#     print("Yolgon: yonlari teng emas")

# 32-misol
# a=int(input("son: "))
# b=int(input("son: "))
# c=int(input("son: "))
# if a == b or a == c or b==c:
#     print("Rost: togri burchakli")
# else:
#     print("Yolgon: togri burchakli emas")

# 33-misol
# a=int(input("son: "))
# b=int(input("son: "))
# c=int(input("son: "))
# if a == b or a == c or b == c:
#     print("Rost: togri tomonli uchburchak yasash mumkin")
# else: 
#     print("Yolgon: yasash mumkin emas")

# 34-misol
# x=int(input("son:"))
# y=int(input("son: "))
# if (x + y) % 2 == 0:
#     print(True)  
# else:
#     print(False)

# 35-misol
# x1=int(input("son: "))
# y1=int(input("son: "))
# x2=int(input("son: "))
# y2=int(input("son: "))
# if (x1 + y1 ) % 2 == ( x2 + y2 ) % 2:
#     print("Rost: ranglar bir xil rangda ")
# else: 
#     print("Yolgon: rangalr bir xil emas ")

# 36-misol
# x1=int(input(" x1 son: "))
# y1=int(input(" y1 son: "))
# x2=int(input(" x2 son: "))
# y2=int(input(" y2 son: "))
# if x1 == x2 or y1 == y2:
#     print("Rost: ruh ikkinchisiga otadi ") 
# else: 
#     print(" Yolgon: ruh ikkinchisiga otmaydi ")

# 37-misol
# x1=int(input("x1: "))
# y1=int(input("y1: "))
# x2=int(input("x2: "))
# y2=int(input("y2: "))
# if abs (x1-x2)<=1 and abs (y1-y2)<=1:
#     print("Rost: shox o`tadi ")
# else: 
#     print("Yolgon: shox bir maydonga otmaydi ")

# 38-misol
# x1=int(input(" x1: " ))
# y1=int(input(" y1: " ))
# x2=int(input(" x2: " ))
# y2=int(input(" y2: " ))
# if abs(x1 - x2) == abs(y1 - y2):
#     print("Rost: fil bir yurishda otadi")
# else:
#     print("Yolgon: fil bir yurishda otmaydi")

# 39-misol
# x1=int(input("x1: "))
# y1=int(input("y1: "))
# x2=int(input("x2: "))
# y2=int(input("y2: "))
# if x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2):
#     print("Rost: farzin bir yurishda otadi")
# else: 
#     print("Yolgon: farzin bir yurishda otmaydi")

# 40-misol
# x1=int(input("x1: "))
# y1=int(input("y1: "))
# x2=int(input("x2: "))
# y2=int(input("y2: "))
# if (abs(x1 - x2) == 2 and abs(y1 - y2) == 1) or (abs(x1 - x2) == 1 and abs(y1 - y2) == 2):
#     print("Rost: ot bir yurishda otmaydi")
# else:
#     print("Yolgon: ot bir yurishda otmaydi")




# Mavzu:If operatori
# Vazifa

# 1-misol
# n=int(input(" son: "))
# if  n>0:
#     n= n+1
#     print(n)
# else:
#     print("musbat emas")

# 2-misol
# n=int(input("son: "))
# if n>0:
#     n= n+1
#     print(n)
# else: 
#     n=n-2
#     print(n)

# 3-misol
# n=int(input("son: "))
# if n>0:
#     n= n+1
#     print(n)
# elif n<0:
#     n=n-2
#     print(n)
# else:
#     n=10
#     print(n)

# 4-misol
# a=int(input("son: "))
# b=int(input("son: "))
# c=int(input("son: "))
# count=0
# if a > 0:
#     count +=1 
# if b > 0:
#     count +=1
# if c > 0:
#     count +=1
#     print(" Musbat son bor", count)

# 5-misol
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# c = int(input("3-son "))
# musbat = 0
# manfiy = 0
# if a > 0:
#     musbat += 1
# elif a < 0:
#     manfiy += 1
# if b > 0:
#     musbat += 1
# elif b < 0:
#     manfiy += 1
# if c > 0:
#     musbat += 1
# elif c < 0:
#     manfiy += 1
# print("Musbat sonlar :", musbat)
# print("Manfiy sonlar :", manfiy)

# 6-misol
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# if a>=b and b>=a:
#     print("eng katta son:", a)
# else:
#      print("eng katta  son:", b)

# 7-misol
# a=int(input("son: "))
# b=int(input("son: "))
# if a<=b: 
#     print("eng kichik son tartib raqami:1")
# else:
#     print("eng kichik son tartib raqami: 2")

# 8-misol
# a=int(input("son: "))
# b=int(input("son: "))
# if a>=b :
#     print("katta son",a)
#     print("kichik son",b)
# else:
#     print("katta son",b)
#     print("kichik son",a)

# 9-misol
# a=float(input("son:"))
# b=float(input("son:"))
# if a>b:
#     a,b=b,a
# print(a,b)

# 10-misol
# A=int(input("son: "))
# B=int(input("son: "))
# if A != B:
#     yigindi = A + B
#     A = yigindi
#     B = yigindi
# else:
#     A = 0
#     B = 0
# print("A =", A)
# print("B =", B)

# 11-misol
# A=int(input("son:"))
# B=int(input("son:"))
# if A != B:
#     katta = max(A, B)
#     A = katta
#     B = katta
# else:
#     A = 0
#     B = 0
# print("A =", A)
# print("B =", B)

# 12-misol
a = int(input())
b = int(input())
c = int(input())

if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)

# 13-misol
a = int(input())
b = int(input())
c = int(input())

if a > b and a < c or a < b and a > c:
    print(a)
elif b > a and b < c or b < a and b > c:
    print(b)
else:
    print(c)

# 14-misol
a = int(input())
b = int(input())
c = int(input())

if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)

# 15-misol
a = int(input())
b = int(input())
c = int(input())

if a + b >= a + c and a + b >= b + c:
    print(a, b)
elif a + c >= a + b and a + c >= b + c:
    print(a, c)
else:
    print(b, c)

# 16-misol
a = int(input())
b = int(input())
c = int(input())

if a < b and b < c:
    print(a*2, b*2, c*2)
else:
    print(-a, -b, -c)


# 17-misol
a = int(input())
b = int(input())
c = int(input())

if a < b and b < c or a > b and b > c:
    print(a*2, b*2, c*2)
else:
    print(-a, -b, -c)


# 18-misol
a = int(input())
b = int(input())
c = int(input())

if a == b:
    print(3)
elif a == c:
    print(2)
else:
    print(1)


# 19-misol
a = int(input())
b = int(input())
c = int(input())
d = int(input())

if b == c and c == d:
    print(1)
elif a == c and c == d:
    print(2)
elif a == b and b == d:
    print(3)
else:
    print(4)


# 20-misol
A = int(input())
B = int(input())
C = int(input())

if A - B < 0:
    d1 = B - A
else:
    d1 = A - B

if A - C < 0:
    d2 = C - A
else:
    d2 = A - C

if d1 < d2:
    print(B, d1)
else:
    print(C, d2)


# 21-misol
x = int(input())
y = int(input())

if x == 0 and y == 0:
    print(0)
elif y == 0:
    print(1)
elif x == 0:
    print(2)
else:
    print(3)


# 22-misol
x = int(input())
y = int(input())

if x > 0 and y > 0:
    print(1)
elif x < 0 and y > 0:
    print(2)
elif x < 0 and y < 0:
    print(3)
else:
    print(4)


# 23-misol
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
x3 = int(input())
y3 = int(input())

if x1 == x2:
    x4 = x3
elif x1 == x3:
    x4 = x2
else:
    x4 = x1

if y1 == y2:
    y4 = y3
elif y1 == y3:
    y4 = y2
else:
    y4 = y1

print(x4, y4)


# # Parkovka


parking = []

qator = int(input("qator: "))
ustun = int(input("ustun: "))

for i in range(qator):
    parking.append([0] * ustun)

print("Boshi:")
for i in range(qator):
    for j in range(ustun):
        print(parking[i][j], end=", ")
    print()

qanchasi = int(input("PARKING: "))

while qanchasi > 0:
    print(f"\nQolgan mashina soni: {qanchasi}")
    row = int(input("row: "))
    col = int(input("col: "))
    if row < 0 or row >= qator or col < 0 or col >= ustun:
        print("Xato joy. Qayta kiriting.")
        continue
    if parking[row][col] != 0:
        print("Bu joyda mashina bor. Boshqa joy tanlang.")
        continue

    car_name = input("car name: ")
    parking[row][col] = car_name
    qanchasi -= 1

print("\nYakuniy holat:")
for i in range(qator):
    for j in range(ustun):
        print(parking[i][j], end=", ")
    print()



# Boshlang'ich ma'lumotlar
parol = "1234"
balans = 1000000

# Til tanlash
print("1 - O'zbekcha")
print("2 - Ruscha")
print("3 - Inglizcha")
til = input("Tilni tanlang: ")


kiritilgan_parol = input("Parolni kiriting: ")

if kiritilgan_parol != parol:
    print("Parol noto‘g‘ri")
else:
    while True:
        print("\n--- Bosh menyu ---")
        print("1 - Balansni tekshirish")
        print("2 - Naqd pul olish")
        print("3 - SMS xabar ulash")
        print("4 - Parolni o‘zgartirish")
        print("5 - Mobil aloqa uchun to‘lov")
        print("6 - Kredit to‘lovlari")
        print("7 - Kommunal to‘lovlar")
        print("0 - Chiqish")

        tanlov = input("Tanlang: ")

       
        if tanlov == "1":
            print("Balansingizda", balans, "so‘m bor")

        
        elif tanlov == "2":
            print("50 100 150 200 300 400")
            summa = int(input("Summani kiriting: "))
            if summa <= balans:
                balans -= summa
                print("Pulni oling")
            else:
                print("Balans yetarli emas")

        
        elif tanlov == "3":
            print("1 - Yoqish")
            print("2 - O‘chirish")
            sms = input("Tanlang: ")
            if sms == "1":
                print("SMS yoqildi")
            else:
                print("SMS o‘chirildi")

        
        elif tanlov == "4":
            yangi = input("Yangi parolni kiriting: ")
            parol = yangi
            print("Parol o‘zgartirildi")

        
        elif tanlov == "5":
            print("1 - Uzmobile")
            print("2 - Beeline")
            print("3 - Ucell")
            print("4 - Mobiuz")
            operator = input("Tanlang: ")
            summa = int(input("Summani kiriting: "))
            if summa <= balans:
                balans -= summa
                print("To‘lov amalga oshirildi")
            else:
                print("Balans yetarli emas")

        
        elif tanlov == "6":
            kredit = int(input("Kredit summasini kiriting: "))
            if kredit <= balans:
                balans -= kredit
                print("Kredit to‘landi")
            else:
                print("Balans yetarli emas")

        
        elif tanlov == "7":
            print("1 - Elektr")
            print("2 - Gaz")
            print("3 - Suv")
            kom = input("Tanlang: ")
            summa = int(input("Summani kiriting: "))
            if summa <= balans:
                balans -= summa
                print("To‘lov amalga oshirildi")
            else:
                print("Balans yetarli emas")

        
        elif tanlov == "0":
            print("Dastur tugadi")
            break

        else:
            print("Noto‘g‘ri tanlov")


# Uy ishi ism: NOSIRJONOVA MOHINUR DONIYORBEK QIZI
# M
for row in range(7):
    for col in range(7):
        if col ==0 or col==6 or ((row ==col) and (col>0 and col<4)) or (row==1 and col==5)or (row==2 and col==4):
            print("*", end ="")
        else :
            print(end=" ")
    print()

# O
for row in range(7):
    for col in range(7):
        if (col == 0 or col == 6) or (row == 0 or row == 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# H 
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# I 
for row in range(7):
    for col in range(7):
        if row == 0 or row == 6 or col == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# N
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == col:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# U
for row in range(7):
    for col in range(7):
        if (col == 0 or col == 6) and row != 6 or (row == 6 and col > 0 and col < 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# R
for row in range(7):
    for col in range(7):
        if col == 0 or (row == 0 or row == 3) and col < 6 or (col == 6 and row < 3) or (row - col == 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()



# N
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == col:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# O
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == 0 or row == 6:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# S

for row in range(7):
    for col in range(7):
        if (row == 0 or row == 3 or row == 6) or (col == 0 and row < 3) or (col == 6 and row > 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# I
for row in range(7):
    for col in range(7):
        if row == 0 or row == 6 or col == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# R
for row in range(7):
    for col in range(7):
        if col == 0 or (row == 0 or row == 3) and col < 6 or (col == 6 and row < 3) or (row - col == 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# J
for row in range(7):
    for col in range(7):
        if row == 0 or col == 3 or (row == 6 and col > 0 and col < 4):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# O
for row in range(7):
    for col in range(7):
        if (col == 0 or col == 6) or (row == 0 or row == 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# N
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == col:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# O
for row in range(7):
    for col in range(7):
        if (col == 0 or col == 6) or (row == 0 or row == 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()



# V
for row in range(7):
    for col in range(7):
        if col == row and row < 4 or col + row == 6 and row < 4 or col == 3 and row >= 4:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# A 
for row in range(7):
    for col in range(7):
        if (col == 0 or col == 6) and row != 0 or row == 0 and col > 0 and col < 6 or row == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# D
for row in range(7):
    for col in range(7):
        if col == 0 or (row == 0 or row == 6) and col < 6 or (col == 6 and row > 0 and row < 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# O
for row in range(7):
    for col in range(7):
        if (col == 0 or col == 6) or (row == 0 or row == 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# N
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == col:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# I
for row in range(7):
    for col in range(7):
        if row == 0 or row == 6 or col == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# Y
for row in range(7):
    for col in range(7):
        if (row == col and row < 4) or (row + col == 6 and row < 4) or (col == 3 and row >= 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# O
for row in range(7):
    for col in range(7):
        if col == 0 or col == 6 or row == 0 or row == 6:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# R
for row in range(7):
    for col in range(7):
        if col == 0 or (row == 0 or row == 3) and col < 6 or (col == 6 and row < 3) or (row - col == 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# B
for row in range(7):
    for col in range(7):
        if col == 0 or (row == 0 or row == 3 or row == 6) and col < 6 or (col == 6 and row != 0 and row != 3 and row != 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# E
for row in range(7):
    for col in range(7):
        if col == 0 or row == 0 or row == 3 or row == 6:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# K
for row in range(7):
    for col in range(7):
        if col == 0 or (row + col == 6 and row < 4) or (row == col and row >= 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# Q
for row in range(7):
    for col in range(7):
        if row == 0 and col > 0 and col < 6 or row == 6 and col > 0 and col < 5 or col == 0 and row > 0 and row < 6 or col == 6 and row > 0 and row < 5 or row == col and row > 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# I
for row in range(7):
    for col in range(7):
        if row == 0 or row == 6 or col == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# Z
for row in range(7):
    for col in range(7):
        if row == 0 or row == 6 or row + col == 6:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# I
for row in range(7):
    for col in range(7):
        if row == 0 or row == 6 or col == 3:
            print("*", end="")
        else:
            print(" ", end="")
    print()



# # Mavzu:While

#1-misol
uzun = int(input())
kichik = int(input())

joy = 0
while joy + kichik <= uzun:
    joy = joy + kichik

print(uzun - joy)


#2-misol
uzun = int(input())
kesma = int(input())

soni = 0
yig = kesma
while yig <= uzun:
    soni = soni + 1
    yig = yig + kesma

print(soni)


#3-misol
son = int(input())
boluvchi = int(input())

butun = 0
qoldiq = son

while qoldiq >= boluvchi:
    qoldiq = qoldiq - boluvchi
    butun = butun + 1

print(butun, qoldiq)


#4-misol
n = int(input())

tekshir = n
while tekshir > 1 and tekshir % 3 == 0:
    tekshir = tekshir // 3

if tekshir == 1:
    print("3 ning darajasi")
else:
    print("3 ning darajasi emas")


#5-misol
n = int(input())

daraja = 0
son = 1
while son < n:
    son = son * 2
    daraja = daraja + 1

print(daraja)


#6-misol
n = int(input())

natija = 1
i = n

while i > 0:
    natija = natija * i
    i = i - 2

print(natija)


#7-misol
n = int(input())

k = 1
while k * k <= n:
    k = k + 1

print(k)


#8-misol
n = int(input())

k = 1
while (k + 1) * (k + 1) <= n:
    k = k + 1

print(k)


#9-misol
n = int(input())
k = 0
daraja = 1
while daraja <= n:
    daraja = daraja * 3
    k = k + 1

print(k)


#10-misol
n = int(input())

k = 0
daraja = 1
while daraja * 3 <= n:
    daraja = daraja * 3
    k = k + 1

print(k)

# Mavzu: For

# 1-misol
k = int(input())
n = int(input())

for i in range(n):
    print(k)


# 2-misol
a = int(input())
b = int(input())

sana = 0
for i in range(a, b + 1):
    print(i)
    sana += 1
print(sana)


# 3-misol
a = int(input())
b = int(input())

sana = 0
for i in range(b - 1, a, -1):
    print(i)
    sana += 1
print(sana)


# 4-misol
narx = float(input())

for kg in range(1, 11):
    print(kg, "kg =", kg * narx)


# 5-misol
narx = float(input())

kg = 0.1
for i in range(9):
    print(round(kg, 1), "kg =", kg * narx)
    kg += 0.1


# 6-misol
narx = float(input())

kg = 1.2
while kg <= 2:
    print(kg, "kg =", kg * narx)
    kg += 0.2


# 7-misol
a = int(input())
b = int(input())

yig = 0
for i in range(a, b + 1):
    yig += i
print(yig)


# 8-misol
a = int(input())
b = int(input())

kop = 1
for i in range(a, b + 1):
    kop *= i
print(kop)


# 9-misol
a = int(input())
b = int(input())

yig = 0
for i in range(a, b + 1):
    yig += i * i
print(yig)


# 10-misol
n = int(input())

s = 0
for i in range(1, n + 1):
    s += 1 / i
print(s)


# 11-misol
n = int(input())

s = 0
for i in range(n + 1):
    s += (n + i) ** 2
print(s)


# 12-misol
n = int(input())

kop = 1
for i in range(1, n + 1):
    kop *= 1 + i / 10
print(kop)


# 13-misol
n = int(input())

s = 0
belgi = 1
for i in range(1, n + 1):
    s += belgi * (1 + i / 10)
    belgi = -belgi
print(s)


# 14-misol
n = int(input())

yig = 0
for i in range(1, n + 1):
    yig += 2 * i - 1
    print(i * i)
print(yig)


# 15-misol
n = int(input())
a = float(input())

dar = 1
for i in range(n):
    dar *= a
print(dar)


# 16-misol
n = int(input())
a = float(input())

dar = 1
for i in range(1, n + 1):
    dar *= a
    print(dar)


# 17-misol
n = int(input())
a = float(input())

dar = 1
yig = 0
for i in range(1, n + 1):
    dar *= a
    print(dar)
    yig += dar
print(yig)


# 18-misol
n = int(input())
a = float(input())

dar = 1
yig = 0
belgi = 1
for i in range(1, n + 1):
    dar *= a
    yig += belgi * dar
    belgi = -belgi
print(yig)


# 19-misol
n = int(input())

fakt = 1
for i in range(1, n + 1):
    fakt *= i
print(fakt)


# 20-misol
n = int(input())

yig = 0
fakt = 1
for i in range(1, n + 1):
    fakt *= i
    yig += fakt
print(yig)


# Mavzu: Funksiya

# 1-misol
def modul_son(x):
    if x < 0:
        return -x
    else:
        return x


# 2-misol
def RaqamlikkaTekshir(matn):
    for belgi in matn:
        if belgi >= '0' and belgi <= '9':
            return True
    return False


# 3-misol
def findNumber(matn):
    raqamlar = ""
    for belgi in matn:
        if belgi >= '0' and belgi <= '9':
            raqamlar += belgi
    return raqamlar


# 4-misol
def findKattaHarf(matn):
    for belgi in matn:
        if belgi >= 'A' and belgi <= 'Z':
            return True
    return False


# 5-misol
def kattaHarf(matn):
    natija = ""
    for belgi in matn:
        if belgi >= 'A' and belgi <= 'Z':
            natija += belgi
    return natija


# 6-misol
def belgilikkaTekshir(matn):
    natija = ""
    for belgi in matn:
        if not (belgi >= 'a' and belgi <= 'z') and not (belgi >= 'A' and belgi <= 'Z') and not (belgi >= '0' and belgi <= '9'):
            natija += belgi
    return natija


# 7-misol
def yigindi_hisobla(a, b):
    yig = 0
    for i in range(a, b + 1):
        yig += i
    return yig


# 8-misol
def teskariSatr(matn):
    natija = ""
    for i in range(len(matn) - 1, -1, -1):
        natija += matn[i]
    print(natija)


# 9-misol
print("Ishlolmadim")


# 10-misol
def yosh_hisobla(tugilgan_yil, hozirgi_yil):
    print(hozirgi_yil - tugilgan_yil)


# 11-misol
def vaqt_hisobla(kun):
    sekund = kun * 24 * 60 * 60
    soat = sekund // 3600
    print("Soat:", soat)


# 12-misol
def eng_katta_raqam(n):
    max_raqam = 0
    while n > 0:
        raqam = n % 10
        if raqam > max_raqam:
            max_raqam = raqam
        n //= 10
    return max_raqam


# 13-misol
def eng_kichik_raqam(n):
    min_raqam = 9
    while n > 0:
        raqam = n % 10
        if raqam < min_raqam:
            min_raqam = raqam
        n //= 10
    return min_raqam


# 14-misol
print("Ishlolmadim")


# 15-misol
def uzunlik_olchov(metr):
    print("sm:", metr * 100)
    print("dm:", metr * 10)
    print("km:", metr / 1000)


# 16-misol
print("Ishlolmadim")


# 17-misol
print("Ishlolmadim")




