""""
Cal: 2-vectors 
    a = [2, 3]
    b = [4, 5]

    2 x 4 = 8
    3 x 5 = 15  --> a + b = 8+15=23
"""

VECTOR_A = [2, 3]   # length: 2
VECTOR_B = [4, 5]


def dot_product(a, b):

    #Rule: both vectors must have same lenght
    if len(a) != len(b):
        raise ValueError("Vectors must have the same length")

    total = 0

    """"
        range(2): 0 and 1 in loop is started from index[0],..,index[n]

            loop1: position=0
                value = a[0] * b[0] = 2*4=8
                total += 8 = 8
            loop2: position=8
                value = a[1] * b[1] = 3*5=15
                total += 15 --> 8+15=23
    """
    for position in range(len(a)):
        product_at_position = a[position] * b[position]
        total += product_at_position

    return total #23 return value 