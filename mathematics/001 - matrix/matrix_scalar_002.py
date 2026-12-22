

SCALARE = 3
MATRIX = [[2, 1],
          [4, 5]]


def scalar(scalar, matrix):
    result_matrix = []

    for row_index in range(len(matrix)):

        current_row = matrix[row_index]

        result_row = []

        for col_index in range(len(current_row)):

            """"
                column index of currnet_row:
                    index:0, 2x3=6
                    index:1, 1x3=3
                    index:2, 4x3=12
                    index:3, 5x3=15
            """
            # print("col_index=", current_row[col_index])
            m_v = scalar * current_row[col_index] 

            result_row.append(m_v)  #[6, 3] [12, 15]

        result_matrix.append(result_row)

    return result_matrix

def main():
    result = scalar(SCALARE, MATRIX)
    print("A x B =", result)
main()