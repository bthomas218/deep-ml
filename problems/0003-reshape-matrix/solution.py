import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    i, j = np.shape(a)
    if i not in new_shape or j not in new_shape:
        return []
    return np.reshape(a, new_shape)