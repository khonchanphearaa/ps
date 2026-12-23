

W = [[1, 2],
     [4, 0]]

X = [[3, 1],
     [1, 2]]

def matrix_multi(f_matrix, s_matrix):

    result_matrix = []

    for row_index in range(len(f_matrix)): #l0: row0: [1, 2]; l1: row2: [4, 0]
        result_row = []

        # print("row_index = ", row_index)  #print l0, l1
        # print("row =", w[row_index])      #print row_index work

        for col_index in range(len(s_matrix[0])):
            total = 0

            # print("row_index =", row_index, " col_index =", col_index, " total =", total)

            for p in range(len(s_matrix)):
                first_number = f_matrix[row_index][p]
                second_number = s_matrix[p][col_index]
                total += first_number * second_number

            result_row.append(total)         # inside loop 2, after loop 3

        result_matrix.append(result_row)     # inside loop 1, after loop 2

    return result_matrix


            


def main():
    result_wx = matrix_multi(W, X)
    result_xw = matrix_multi(X, W)
    print("W . X =", result_wx)
    print("X . W =", result_xw)

main()
