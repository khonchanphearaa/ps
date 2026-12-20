

A = [3, 5, 6] # vector = 3 langth
B = [9, 2, 5]
C = [2, 4, 8]

def cal(a, b, c):
    if len(a) != len(b) or len(b) != len(c):
        raise ValueError("vecotr 3 must have the same length")

    total = 0

    """"
        range(3): 0, 1, 2 
        Cal:
            loop1: p=0
                v = p[0]*[0]*p[0] = 3*9*2=54
                total += v --> 0+54=54
            loop2: p=1
                v = p[1]*p[1]*p[1] = 5*2*4=40
                total += v --> 54+40=94
            loop3: p=2
                v = p[2]*p[2]*p[2] = 6*5*8=240
                total += v --> 94+240=334

    """
    for p in range(len(a)):
        v = a[p] * b[p] * c[p]
        total += v

    return total #334 return value after calculate