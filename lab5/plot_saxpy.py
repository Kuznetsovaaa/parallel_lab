import matplotlib.pyplot as plt
import numpy as np

labels = ['ISPC (без задач)', 'ISPC (с задачами)']
time_ms = [20.029, 18.805]
bandwidth = [14.879, 15.848]

x = np.arange(len(labels))
width = 0.35

fig, ax1 = plt.subplots(figsize=(10, 6))

rects1 = ax1.bar(x - width/2, time_ms, width, label='Время (мс)', color='tab:blue')
ax1.set_ylabel('Время (мс)', color='tab:blue')
ax1.set_xticks(x)
ax1.set_xticklabels(labels)
ax1.tick_params(axis='y', labelcolor='tab:blue')

ax2 = ax1.twinx()
rects2 = ax2.bar(x + width/2, bandwidth, width, label='Пропускная способность (GB/s)', color='tab:orange')
ax2.set_ylabel('Пропускная способность (GB/s)', color='tab:orange')
ax2.tick_params(axis='y', labelcolor='tab:orange')

fig.tight_layout()
plt.title('Сравнение производительности SAXPY')
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.savefig('saxpy_plot.png', dpi=300, bbox_inches='tight')
plt.show()
