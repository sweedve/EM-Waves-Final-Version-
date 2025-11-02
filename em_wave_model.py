#1
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from pathlib import Path

#2
results_dir = Path("./results")
results_dir.mkdir(exist_ok=True)

#3
print("\n=== модель эм-волны: вакуум и диэлектрик ===")

#4
# скорость света
c = 3e8
# частота
f = 1e9
# амплитуда
e0 = 1.0
# расстояние
x_max = 10.0
# время
t = 0.0

# вакуум
epsilon_r_vac = 1.0
sigma_vac = 0.0
alpha_vac = 0.0

# стекло
epsilon_r_glass = 4.0
sigma_glass = 8.3e-4
alpha_glass = 0.05

#5
# угловая частота
omega = 2 * np.pi * f

# вакуум
lambda_vac = c / f
k_vac = 2 * np.pi / lambda_vac
v_vac = c / np.sqrt(epsilon_r_vac)

# стекло
lambda_glass = c / (f * np.sqrt(epsilon_r_glass))
k_glass = 2 * np.pi / lambda_glass
v_glass = c / np.sqrt(epsilon_r_glass)

#6
print(f"частота: {f/1e9:.1f} ггц")
print(f"вакуум: λ = {lambda_vac:.3f} м, v = {v_vac:.2e} м/с")
print(f"стекло: λ = {lambda_glass:.3f} м, v = {v_glass:.2e} м/с, α = {alpha_glass:.3f} м⁻¹")

#7
# сетка по x
x = np.linspace(0, x_max, 1000)

#8
# поле в вакууме
e_vac = e0 * np.exp(-alpha_vac * x) * np.cos(k_vac * x - omega * t)
# поле в стекле
e_glass = e0 * np.exp(-alpha_glass * x) * np.cos(k_glass * x - omega * t)

#9
# график: вакуум
plt.figure(figsize=(10, 5))
plt.plot(x, e_vac, 'b-', linewidth=2)
plt.axhline(0, color='k', linewidth=0.5)
plt.title(f'эм-волна в вакууме (t = 0, λ = {lambda_vac:.3f} м)')
plt.xlabel('расстояние x, м')
plt.ylabel('e, в/м')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(results_dir / 'wave_vacuum.png', dpi=300)
plt.close()

# график: стекло
plt.figure(figsize=(10, 5))
plt.plot(x, e_glass, 'r-', linewidth=2)
plt.axhline(0, color='k', linewidth=0.5)
plt.title(f'эм-волна в стекле (t = 0, λ = {lambda_glass:.3f} м, α = 0.05 м⁻¹)')
plt.xlabel('расстояние x, м')
plt.ylabel('e, в/м')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(results_dir / 'wave_glass.png', dpi=300)
plt.close()

# график: сравнение
plt.figure(figsize=(10, 6))
plt.plot(x, e_vac, 'b-', linewidth=2, label=f'вакуум (λ = {lambda_vac:.3f} м)')
plt.plot(x, e_glass, 'r--', linewidth=2, label=f'стекло (λ = {lambda_glass:.3f} м, α = 0.05 м⁻¹)')
plt.axhline(0, color='k', linewidth=0.5)
plt.title('сравнение эм-волны в вакууме и диэлектрике (t = 0)')
plt.xlabel('расстояние x, м')
plt.ylabel('электрическое поле e, в/м')
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(results_dir / 'wave_comparison.png', dpi=300)
plt.close()

#10
print("графики сохранены:")
print("   → wave_vacuum.png")
print("   → wave_glass.png")
print("   → wave_comparison.png")

#11
print(f"амплитуда на x = 10 м:")
print(f"   вакуум:  {e_vac[-1]:.3f} в/м")
print(f"   стекло:  {e_glass[-1]:.3f} в/м")
print("готово к следующему этапу!")

#12 доп
# анимация: вакуум + стекло
fig, ax = plt.subplots(figsize=(10, 5))
line_vac, = ax.plot([], [], 'b-', linewidth=2, label='вакуум')
line_glass, = ax.plot([], [], 'r--', linewidth=2, label='стекло')
ax.set_xlim(0, x_max)
ax.set_ylim(-1.1, 1.1)
ax.set_title('распространение эм-волны (t = 0–10 нс)')
ax.set_xlabel('расстояние x, м')
ax.set_ylabel('e, в/м')
ax.grid(True, alpha=0.3)
ax.legend()

def animate(frame):
    t = frame * 1e-10
    e_vac = e0 * np.exp(-alpha_vac * x) * np.cos(k_vac * x - omega * t)
    e_glass = e0 * np.exp(-alpha_glass * x) * np.cos(k_glass * x - omega * t)
    line_vac.set_data(x, e_vac)
    line_glass.set_data(x, e_glass)
    ax.set_title(f't = {t*1e9:.1f} нс')
    return line_vac, line_glass

anim = FuncAnimation(fig, animate, frames=100, interval=100, blit=True)
anim.save(results_dir / 'animation.gif', writer='pillow', fps=10)
plt.close()

#13 доп
# критическое затухание
e_crit = e0 * np.exp(-alpha_glass * x) * np.cos(k_glass * x)  # σ_кр
plt.figure(figsize=(10, 5))
plt.plot(x, e_crit, 'g-', linewidth=2)
plt.title('критическое затухание')
plt.xlabel('x, м')
plt.ylabel('e, в/м')
plt.grid(True, alpha=0.3)
plt.savefig(results_dir / 'critical_damping.png', dpi=300)
plt.close()

#14 доп
# вода
e_water = e0 * np.exp(-30 * x) * np.cos(omega * np.sqrt(80) / c * x)
plt.figure(figsize=(10, 5))
plt.plot(x, e_water, 'm-', linewidth=2)
plt.title('волна в воде (α ≈ 30 м⁻¹)')
plt.xlabel('x, м')
plt.ylabel('e, в/м')
plt.grid(True, alpha=0.3)
plt.savefig(results_dir / 'water_attenuation.png', dpi=300)
plt.close()

#15 доп
print("добавлено: animation.gif, critical_damping.png, water_attenuation.png")

#16 доп.доп — параметрический анализ α от f и σ
print("\n=== 3.4 параметрический анализ ===")

# параметры
c = 3e8
omega_0 = 2 * np.pi * 1e9  # базовая ω
epsilon_0 = 8.85e-12
mu_0 = 4 * np.pi * 1e-7
epsilon_r = 4.0  # стекло
sigma_crit = 2 * np.sqrt(epsilon_r * epsilon_0 / mu_0) * omega_0  # критическое σ

# 16.1. α от частоты f (стекло, σ = 8.3e-4)
f_range = np.logspace(8, 10, 100)  # 0.1–10 ГГц
alpha_f = []
for f in f_range:
    omega = 2 * np.pi * f
    sigma = 8.3e-4
    alpha = (sigma / 2) * np.sqrt(mu_0 / (epsilon_r * epsilon_0)) * np.sqrt(np.sqrt(1 + (sigma/(omega*epsilon_r*epsilon_0))**2) - 1)
    alpha_f.append(alpha)

plt.figure(figsize=(10, 5))
plt.loglog(f_range/1e9, alpha_f, 'b-', linewidth=2)
plt.title('зависимость α от частоты f (стекло, σ = 8.3e-4 См/м)')
plt.xlabel('частота f, ггц')
plt.ylabel('коэффициент затухания α, м⁻¹')
plt.grid(True, which='both', alpha=0.3)
plt.tight_layout()
plt.savefig(results_dir / 'alpha_vs_freq.png', dpi=300)
plt.close()

# 16.2. α от σ (f = 1 ГГц)
sigma_range = np.logspace(-4, 0, 100)  # 10e-4–1 См/м
alpha_sigma = []
for sigma in sigma_range:
    omega = omega_0
    alpha = (sigma / 2) * np.sqrt(mu_0 / (epsilon_r * epsilon_0)) * np.sqrt(np.sqrt(1 + (sigma/(omega*epsilon_r*epsilon_0))**2) - 1)
    alpha_sigma.append(alpha)

plt.figure(figsize=(10, 5))
plt.loglog(sigma_range, alpha_sigma, 'r-', linewidth=2)
plt.axvline(sigma_crit, color='g', linestyle='--', label=f'критическое σ ≈ {sigma_crit:.2e} См/м')
plt.title('зависимость α от проводимости σ (f = 1 ГГц)')
plt.xlabel('проводимость σ, См/м')
plt.ylabel('коэффициент затухания α, м⁻¹')
plt.legend()
plt.grid(True, which='both', alpha=0.3)
plt.tight_layout()
plt.savefig(results_dir / 'alpha_vs_sigma.png', dpi=300)
plt.close()

#17 доп.доп.
print("файлы сохранены:")
print("   → alpha_vs_freq.png")
print("   → alpha_vs_sigma.png")
print("3.4 завершено!")
print("готово к главе 5: результаты")