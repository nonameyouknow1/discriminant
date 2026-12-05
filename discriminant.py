a = int(input())
b = int(input())
c = int(input())
if a == 0:
    print('not a quadratic equation!')
else:
    d = b ** 2 - 4 * a * c
    if d > 0:
        print('2 roots', (-b + d ** 0.5) / (2 * a), (-b - d ** 0.5) / (2 * a))
    elif d < 0:
        print('no roots')
    elif d == 0:
        print('1 root', -b / (2 * a))
