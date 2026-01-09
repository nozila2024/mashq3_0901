#1-misol
sonlar = [2, 4, 6, 8]
print(sonlar)

#2-misol
sonlar = [1, 3, 5, 7]
yigindi = 0
for i in sonlar:
    yigindi += i
print(yigindi)

#3-misol
max_son = sonlar[0]
for i in sonlar:
    if i > max_son:
        max_son = i
print(max_son)

#4-misol
n = int(input("Nechta son: "))
sonlar = []
for i in range(n):
    sonlar.append(int(input("Son: ")))
print(sonlar)

#5-misol
sonlar = [1, 2, 3, 4, 5, 6]
for i in sonlar:
    if i % 2 == 0:
        print(i)
