
MATRIX_A = [[2, 1],
            [4, 5]]
MATRIX_B = [[3, 0],
            [1, 2]]

def add_matrix(f_matrix, s_matrix):

    r_matrix = []

    for row_index in range(len(f_matrix)):
        f_row = f_matrix[row_index]     # l0: [2, 1] [3, 0] 
        s_row = s_matrix[row_index]     # l1: [4, 5] [1, 2]
        
    
        # print the loop workflow process 
        # print("first row = ", [row_index],f_row)     
        # print("second row = ", [row_index],s_row)

        r_row = []

        for col_index in range(len(f_row)):
            
            # print the loop on process
            # print("f_row =", f_row[col_index])  
            # print("s_row =", s_row[col_index])  

            """"
                this proccess:
                    row_index:0, col_index:0 = 2 + 3 = 5
                    row_index:1, col_index:1 = 1 + 0 = 0
                    row_index:2, col_index:2 = 4 + 1 = 5
                    row_index:3, col_index:3 = 5 + 2 = 7
            """

            add_value = f_row[col_index] + s_row[col_index]
            print("add value =", add_value)

            r_row.append(add_value)

        r_matrix.append(r_row)

    return r_matrix


def main():
    reuslt = add_matrix(MATRIX_A, MATRIX_B)
    print("A + B = ", reuslt)

main()


        
    
    