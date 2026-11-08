from typing import List

def integral_view(image: List[List[int]]) -> List[List[int]]:
    rows = len(image)
    cols = len(image[0])
    ii = [[0] * cols for _ in range(rows)]
    for y in range(rows):
        for x in range(cols):
            val = image[y][x]
            top = ii[y - 1][x] if y > 0 else 0
            left = ii[y][x - 1] if x > 0 else 0
            diag = ii[y - 1][x - 1] if (y > 0 and x > 0) else 0
            ii[y][x] = val + top + left - diag
    return ii
