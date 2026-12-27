def double(n):
    return 2 * n

def squ(n):
    return n * n
a = [1, 2, 3, 4]
res = list(map(double, a))
sq = list(map(squ, a))
print(res)
print(sq)