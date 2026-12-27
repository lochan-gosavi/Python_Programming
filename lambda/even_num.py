# def even(n):
#     if(n % 2 == 0):
#         print("Even")
#     else:
#         print("Odd")
# even(5)
# even(3)
# even(2)

#_____if(condn) else _____              python
#(condition)? true : false;             cpp,java

even = lambda n: "Even" if(n % 2 == 0) else ("Odd")
print(even(5))
print(even(3))
print(even(2)) 