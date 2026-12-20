
MATRIX_A = [[2, 1],
            [4, 5]]
MATRIX_B = [[3, 0],
            [1, 2]]

def add_matrix(f_matrix, s_matrix):

    r_matrix = []

    for row_index in range(len(f_matrix)):
        f_row = f_matrix[row_index]     #l0: [2, 1], l1: [4, 5]
        s_row = s_matrix[row_index]     #l0: [3, 0], l1: [1, 2]

        

        # print the loop workflow process 
        # print("first row = ", [row_index],f_row)     
        # print("second row = ", [row_index],s_row)

        r_row = []

        for col_index in range(len(f_row)):
            add_value = f_row[col_index] + s_row[col_index]
            print("add value =", add_value)

            r_row.append(add_value)

        r_matrix.append(r_row)

    return r_matrix


def main():
    reuslt = add_matrix(MATRIX_A, MATRIX_B)
    print("A + B = ", reuslt)

main()


        
    
    