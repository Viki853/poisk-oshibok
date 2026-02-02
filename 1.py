#n = input() - на вход идет сторока,потом арифметические действия
#produkt = n % 10 - меняем ,пототму что порследняя цифра буцдет умножаться дважлы
#while n > 10: - послденяя цифра не будет учитываться ,если число однозначно
#digit = n % 10
#produkt = produkt * digit
#n//= 10
#print(produkt)

n = int(input())
produkt = 1
while n > 0:
    digit = n % 10
    produkt = produkt * digit
    n//= 10
print(produkt)
