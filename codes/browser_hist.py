a = []
ptr = -1
def visit():
    str = input('Enter site ')
    a.append(str)
    print(str)
    ptr += 1

def back():
    print()
    #ptr -= 1

def forward():
    print(a[ptr+1])
    #ptr += 1

visit()
print("a is ", a)
visit()
print("a is ", a)
visit()
print("a is ", a)
back()
print("a is ", a)
forward()
print("a is ", a)

