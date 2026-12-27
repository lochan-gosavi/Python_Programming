fruits = ['apple', 'banana', 'grapes', 'guava']
res = list(map(str.upper, fruits))
print(res)

#first letter
fl = list(map(lambda s: s[0], fruits))
print(fl)

flowers = ['    Champaa    ', 'Rose      ', '   Lotus      ']
res2 = list(map(str.strip, flowers))
print(res2)
