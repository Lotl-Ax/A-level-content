def factorial(n, total, i):
    if i <= n:
        total = total * i
        i += 1
        print(total)
        factorial(n, total, i)


total = 1
i = 2
n = 5
print(total)
factorial(n,total,i)