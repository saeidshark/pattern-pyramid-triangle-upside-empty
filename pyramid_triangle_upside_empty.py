x = 10

for i in range(x):
    for j in range(i):
        print(' ', end='')
    for k in range(2 * (x - i) - 1):
        if k == 0 or k == 2 * (x - i) - 2 or i == 0:
            print('*', end='')
        else:
            print(' ', end='')
    print()
