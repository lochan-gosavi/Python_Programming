s = ['1', '2', '3', '4']
a = ['5','6']
b = ['4', '5']
c = ['5', '8']
#res = list(map(int, s, a, b, c))

#Combine result
res = list(map(int, s + a + b + c))

#Separator Result:
res1 = [list(map(int, l)) for l in (s, a, b, c)]
print(res)
print(res1)

