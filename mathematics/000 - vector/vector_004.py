
A = [1, 2]
B = [3, 4]

def cal0(a, b):
    t=0

    """"
        l1: p=0
            v=1x3=3
            t += 0+3=3
        l2: p=1
            v=2x4=8
            t += 3+8=11
    """
    for p in range(len(a)):
        v = a[p] * b[p]
        t += v
    return t


# index[0],...index[2]
A1 = [2, 0, 5]  #index[0]=2, index[1]=0, index[2]=5
B1 = [1, 7, 2]

def cal1(a, b):
    t=0

    """"
        l1: p=0
            v=2x1=2, t += 0+2=2
        l2: p=1
            v=0x7=0, t += 2+0=2
        l3: p=2
            v=5x2=10, t += 2+10=12
    """
    for p in range(len(a)):
        v = a[p] * b[p]
        t += v
    return t    # t = 12


A2 = [-1, 3]
B2 = [4, 2]

def cal2(a, b):
    t=0
    """"
        l1: p=0
            v=(-1)x4=-4, t += 0+(-4) = -4
        l2: p=1
            v=3x2=6, t+= -4+6=2
    """
    for p in range(len(a)):
       v = a[p] * b[p]
       t += v
    return t # t=2


# a = [1, 2, 3], b = [w, 1, 1]: Wether w = ? if vectors: a · b = 10?
A3 = [1, 2, 3]
# B3 = [w, 1, 1]

target = 10
fw=0
lw=10

""""
    solve in math:
        p1: 1xw + 2x1 + 3x1 = 10
        p2: w + 2 + 3 = 10
        p3: w + 5 = 10
        p4: w = 10 - 5 = 5
        result: w = -5
    """
def cal3(a, b):
    t=0
    for p in range(len(a)):
        v = a[p] * b[p]
        t = t + v
    return t

                   

def main():

    r0 = cal0(A, B)
    print("A x B = ", r0)  # result = 11

    r1 = cal1(A1, B1)
    print("A x B = ", r1)  # result = 12

    r2 = cal2(A2, B2)
    print("A x B = ", r2)  # result = 2

    for w in range(fw, lw + 1):
        b3 = [w, 1, 1]
        r3 = cal3(A3, b3)
        print("w =", w, " result =", r3)
        if r3 == target:
            print(" found: w =", w) # result = 5
    
main()