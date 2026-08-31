grid: list[list[int]] = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

def flatten_matrix(matrix: list[list[int]]) -> list[int]:
    return [num for row in matrix for num in row]

def scale_matrix(matrix: list[list[int]], multiplier: int) -> list[list[int]]:
    return [[num * multiplier for num in row] for row in matrix]

def transpose_matrix(matrix: list[list[int]]) -> list[list[int]]:
    return [[row[idx] for row in matrix] for idx in range(len(matrix[0]))]
