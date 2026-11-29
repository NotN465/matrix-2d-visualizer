import numpy as np
import math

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
def translate_with_vector(matrix: np.ndarray, x, y):
    translate_matrix: np.ndarray = np.zeros(matrix.shape)
    for i in range(len(matrix[0])):
        print(i)
        translate_matrix[0,i] = matrix[0,i] + x
        translate_matrix[1,i] = matrix[1,i] + y
    return translate_matrix 

def rotate_around_point(matrix: np.ndarray, angle, dot_x, dot_y):
    trigonometric_matrix: np.ndarray = np.array([
        [math.cos(math.radians(angle)),-math.sin(math.radians(angle))],[math.sin(math.radians(angle)),math.cos(math.radians(angle))]
    ])
    print(trigonometric_matrix)

    rotated_matrix: np.ndarray = np.zeros(matrix.shape)
    
    # Go through all points
    for i in range(matrix.shape[1]):
        # Get the current point and subtract the point of rotation (if it's (0,0) it will change nothing)
        current_point : np.ndarray = np.array([
            [ matrix[0,i] - dot_x],[matrix[1,i] - dot_y]
        ])
        rotated_point: np.ndarray = multiply_matrices(trigonometric_matrix, current_point)

        
        # Set the new points accordingly
        rotated_matrix[0,i] = rotated_point[0,0] + dot_x
        rotated_matrix[1,i] = rotated_point[1,0] + dot_y
    print(f"rotated matrix: {rotated_matrix}")
    return rotated_matrix

    
 
