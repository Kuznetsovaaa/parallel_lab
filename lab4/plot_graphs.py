import matplotlib.pyplot as plt

sizes = [200, 400, 800, 1200, 1600, 2000]

times_b8 =  [0.051648, 0.411424, 3.90272, 10.5605, 31.1461, 49.7602]
times_b16 = [0.07744,  0.327712, 3.03718, 8.63898, 26.2083, 48.8052]
times_b32 = [0.070752, 0.296448, 2.04656, 7.38614, 17.1377, 33.7362]

plt.figure(figsize=(10, 6))
plt.plot(sizes, times_b8, marker='o', label='Блок 8x8')
plt.plot(sizes, times_b16, marker='s', label='Блок 16x16')
plt.plot(sizes, times_b32, marker='^', label='Блок 32x32')

plt.title('Сравнение времени выполнения для разных размеров блоков', fontsize=14)
plt.xlabel('Размер матрицы (N x N)', fontsize=12)
plt.ylabel('Время выполнения (мс)', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

plt.savefig('plot_blocks.png', dpi=300, bbox_inches='tight')
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(sizes, times_b16, marker='o', color='b', linewidth=2, markersize=8)

plt.title('Зависимость времени перемножения матриц от их размера (CUDA, блок 16x16)', fontsize=14)
plt.xlabel('Размер матрицы (N x N)', fontsize=12)
plt.ylabel('Время выполнения (мс)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)

plt.savefig('plot_size.png', dpi=300, bbox_inches='tight')
plt.show()
