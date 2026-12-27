a = [1, 2, 3, 4]
res = list(map(lambda x : x * x ,a))
print(res)

res1 = list(map(lambda x : x * 2, a))
print(res1)

cube = list(map(lambda x : x ** 3, a))          #x ** 3 = x^3
print(cube)