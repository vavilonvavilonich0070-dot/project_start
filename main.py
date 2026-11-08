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

def rect_sum(image: List[List[int]], x1: int, y1: int, x2: int, y2: int) -> int:
    ii = integral_view(image)
    c = ii[y2][x2]
    b = ii[y1 - 1][x2] if y1 > 0 else 0
    d = ii[y2][x1 - 1] if x1 > 0 else 0
    a = ii[y1 - 1][x1 - 1] if (x1 > 0 and y1 > 0) else 0
    return c - b - d + a

if __name__ == "__main__":
    # Пример 1: Матрица из задания (рисунок 5.1)
    img = [
        [32, 39,  2, 20,  8, 13],
        [15, 14, 11, 12, 13, 14],
        [ 7, 14,  1,  0, 14,  6],
        [ 5, 13, 10, 13,  8,  1],
        [ 0,  2, 12, 20, 15,  7],
        [23, 54, 11, 10, 76, 30],
        [11, 25, 77, 22, 15, 42],
        [45, 33, 65,  3, 17,  8],
        [25,  1, 54, 54, 88,  6]
    ]
    ii = integral_view(img)
    print("=== Пример 1 (из задания, рис. 5.1) ===")
    print(f"Контрольные точки: A={ii[4][2]}, B={ii[4][5]}, D={ii[8][2]}, C={ii[8][5]}")
    print("Сумма выделенного прямоугольника S =", rect_sum(img, 3, 5, 5, 8))

    # Пример 2: Свой пример (матрица 3x3)
    my_img = [
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ]
    print("\n=== Пример 2 (собственный пример) ===")
    print("Интегральная матрица:", integral_view(my_img))
    print("Сумма квадрата (от 1,1 до 2,2):", rect_sum(my_img, 1, 1, 2, 2))
