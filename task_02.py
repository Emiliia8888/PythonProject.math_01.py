import numpy as np

# Вектори
u = np.array([8, 2, 5])
vA = np.array([9, 1, 2])
vB = np.array([1, 9, 8])
vC = np.array([7, 2, 6])

# Функція косинусної подібності
def cosine_similarity(u, v):
    return np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))

# Обчислення
sim_A = cosine_similarity(u, vA)
sim_B = cosine_similarity(u, vB)
sim_C = cosine_similarity(u, vC)

# Вивід
print("Схожість з фільмом A:", sim_A)
print("Схожість з фільмом B:", sim_B)
print("Схожість з фільмом C:", sim_C)

# Найкращий фільм
best_movie = max(
    {'A': sim_A, 'B': sim_B, 'C': sim_C},
    key=lambda x: {'A': sim_A, 'B': sim_B, 'C': sim_C}[x]
)

print("Найбільш рекомендований фільм:", best_movie)
