P = [[1, 2], #row0
     [3, 4], #row1
     [5, 6]] #row2


def transpose(matrix):
    result_matrix = []

    for col_index in range(len(matrix[0])):
        # print("col_index ", matrix)
        result_row = []

        for row_index in range(len(matrix)):
            # print("row_index ", row_index)
            # print("col_index", col_index, " row_index", row_index, " value", matrix[row_index][col_index])
            result_row.append(matrix[row_index][col_index])
        result_matrix.append(result_row)
    return result_matrix
        

def main():
    r = transpose(P)
    print("T =", r)
main()
