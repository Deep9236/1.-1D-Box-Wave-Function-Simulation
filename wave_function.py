import numpy as np
import matplotlib.pyplot as plt

# बॉक्स की लंबाई को 2.0 किया गया है
L = 2.0  
x = np.linspace(0, L, 500)
states = [1, 2, 3, 4]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 8))

for n in states:
    psi = np.sqrt(2 / L) * np.sin(n * np.pi * x / L)
    prob_density = psi**2
    ax1.plot(x, psi, linewidth=2, label=f'n = {n}')
    # नीचे वाले ग्राफ के लिए डैश (--) लाइन स्टाइल
    ax2.plot(x, prob_density, linewidth=2, linestyle='--', label=f'n = {n}')

ax1.set_title('1D Box Wave Functions ($\psi_n$) - By Deependra Yadav', fontsize=12, fontweight='bold')
ax1.set_ylabel('Wave Function $\psi_n(x)$')
ax1.axhline(0, color='black', linewidth=0.8, linestyle=':')
ax1.legend(loc='upper right')
ax1.grid(True, alpha=0.6)

ax2.set_title('Probability Density ($|\psi_n|^2$) [MSc Physics Sem-1] - By Deependra Yadav', fontsize=12, fontweight='bold')
ax2.set_xlabel('Position inside the box (x)')
ax2.set_ylabel('Probability $|\psi_n(x)|^2$')
ax2.legend(loc='upper right')
ax2.grid(True, alpha=0.6)

plt.tight_layout()
plt.savefig('wave_function_deependra.png', dpi=300)
plt.show()
