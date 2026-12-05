a = int(input())
b = int(input())
c = int(input())
d = b ** 2 - 4 * a * c
if a == 0:
    print('это не квадратное уравнение!')
elif d > 0:
    print('2 корня', (-b + d ** 0.5) / (2 * a), (-b - d ** 0.5) / (2 * a))
elif d < 0:
    print('нет корней')
elif d == 0:
    print('1 корень', -b / (2 * a))
