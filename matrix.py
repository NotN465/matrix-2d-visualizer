import numpy as np

def add_sub_matrices(matrix1: np.ndarray, matrix2: np.ndarray, add_sub: bool):
    if matrix1.shape != matrix2.shape:
        raise Exception("Can't add matrices that are of different shape")
    addition_shape: tuple[int] = matrix1.shape
    
    addition_matrix: np.ndarray = np.zeros(addition_shape)
    for i in range(addition_shape[0]):
        for j in range(addition_shape[1]):
            # Checks if it needs to add or subract the elements
            if add_sub:
                addition_matrix[i,j] = matrix1[i,j] + matrix2[i,j] 
            else:
                addition_matrix[i,j] = matrix1[i,j] - matrix2[i,j] 

    return addition_matrix

def multiply_and_add_matrices_rows(matrix_row1: list, matrix_row2: list):
    return sum(np.multiply(matrix_row1, matrix_row2)) 
def multiply_matrices(matrix1: np.ndarray, matrix2: np.ndarray):
    matrix1_shape: list = matrix1.shape
    matrix2_shape: list = matrix2.shape

    if matrix1_shape[1] != matrix2_shape[0] and matrix1_shape[0] != matrix2_shape[1]:
        raise Exception("Given matrices are not chained matrices.")
    new_matrix: np.ndarray = np.zeros((matrix1_shape[0], matrix2_shape[1])) 
    for i in range(matrix1_shape[0]):
        for j in range(matrix2_shape[1]):
            matrix2_row: list = []
            for k in range(matrix2_shape[0]):
                matrix2_row.append(matrix2[k][j])
            #print(matrix1[i], matrix2_row, multiply_and_add_matrices_rows(matrix1[i], matrix2_row), i, j)
            new_matrix[i][j] = multiply_and_add_matrices_rows(matrix1[i], matrix2_row)
    return new_matrix

            
