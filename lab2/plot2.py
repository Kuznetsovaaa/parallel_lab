import matplotlib.pyplot as plt
import numpy as np

# --- Данные из экспериментов ---
# 1. Зависимость времени от размера (потоки=4)
n_sizes = [200, 400, 800, 1200, 1600, 2000]
t_sizes = [0.006485, 0.068725, 0.767501, 3.08713, 13.5022, 29.619]

# 2. Зависимость времени от потоков (размер=1200)
threads = [1, 2, 4, 6, 8, 12]
t_threads = [10.6404, 4.60337, 3.12523, 2.4778, 2.03473, 1.94555]

# --- График 1: Время от размера ---
plt.figure(figsize=(8, 5))
plt.plot(n_sizes, t_sizes, marker='o', color='navy')
plt.xlabel('Размер матрицы n')
plt.ylabel('Время, сек')
plt.title('Зависимость времени от размера матрицы (4 потока)')
plt.grid(True)
plt.savefig('graph1_size.png', dpi=150)

# --- График 2: Ускорение от потоков ---
speedup = [t_threads[0] / t for t in t_threads]

plt.figure(figsize=(8, 5))
plt.plot(threads, speedup, marker='o', color='green', label='Фактическое ускорение')
plt.plot(threads, threads, linestyle='--', color='gray', label='Идеальное ускорение (y=x)')
plt.xlabel('Количество потоков')
plt.ylabel('Ускорение')
plt.title('Ускорение от числа потоков (n=1200)')
plt.grid(True)
plt.legend()
plt.savefig('graph2_speedup.png', dpi=150)

print("Графики сохранены: graph1_size.png, graph2_speedup.png")