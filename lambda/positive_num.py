# def num(n):
#     if n > 0:
#         print("Positive")
#     elif n < 0:
#         print("Negative")
#     else :
#         print("Zero")

# num(45)
# num(0)
# num(-23)


# ______ if(condition) else ____________ if(condition) else ______

num = lambda n : "Positive" if n > 0 else "Negative" if n < 0 else "Zero"
print(num(45))
print(num(-23))
print(num(0))