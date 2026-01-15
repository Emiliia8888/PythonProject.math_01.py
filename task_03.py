import numpy as np

# Матриця коефіцієнтів
A = np.array([
    [4, 4, 6],
    [1, 1, 2],
    [1, 2, 4]
])

# Вектор витрат
b = np.array([460, 130, 240])

# Обчислення визначника
det_A = np.linalg.det(A)
print("Визначник матриці A:", det_A)

if det_A != 0:
    print("Система має єдиний розв’язок\n")

    # Розв'язання системи
    x = np.linalg.solve(A, b)
    print("Кількість дронів (x1, x2, x3):", x)

    # Перевірка
    check = A @ x
    print("\nПеревірка A · x =", check)
else:
    print("Система не має єдиного розв’язку")
