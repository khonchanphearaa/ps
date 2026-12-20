
VECTOR_A = [-3, 4]
VECTOR_B = [4, -2]


def cal(a, b):
    total=0

    #loop1: (-3)x4 = -12, total = 0 + (-12) = -12
    #loop2: 4x(-2) = -8, total = (-12) + (-8) = -20
    for p in range(len(a)):
        v = a[p] * b[p]
        total += v
    return total

def cal1(a, b):
    t=0

    """
        loop1: p=0
            v = (-3)x4 = -12
            t += 0+(-12) = -12
        loop2: p=1
            v = (4)x(-2) = -8
            t += (-12) + (-8) = -20
    """
    for p in range(len(a)):
        v = a[p] * b[p]
        t += v
    return t


A = [-3, 4, -2]
B = [6, 3, -7]
C = [3, -3, 2]

def cal_3vectors(a, b, c):
    t=0

    """
        l1: p=0
            v = (-3)x6x3 = -54
            t += 0+(-54) = -54
        l2: p=1
            v = 4x3x(-3) = -36
            t += -54+(-36) = -90
        l3: p=2
            v = (-2)x(-7)x2 = 28
            t += (-90)+28 = -62
    """
    for p in range(len(a)):
        v = a[p] * b[p] * c[p]
        t += v
    return t #-62



def main():
    print("cal          : a . b     =", cal(VECTOR_A, VECTOR_B))
    print("cal1         : a . b     =", cal1(VECTOR_A, VECTOR_B))
    print("cal_3vectors : a * b * c =", cal_3vectors(A, B, C))

main()