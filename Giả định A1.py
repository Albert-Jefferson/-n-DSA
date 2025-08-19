import numpy as np
import matplotlib.pyplot as plt

# Định nghĩa các hệ số của SDE
def f_coeff(t, x):
    """Hệ số trôi: f(t, x)"""
    return -x * (np.sin(t)**2 + 1)

def sigma_coeff(t, x):
    """Hệ số khuếch tán: sigma(t, x)"""
    return 0.1 * np.sqrt(1 + x**2) * np.cos(t)

# Chọn một giá trị x cố định để minh họa
fixed_x_value = 1.0 # Ví dụ: x = 1.0

# Dải thời gian để vẽ biểu đồ (chọn vài chu kỳ)
# Chu kỳ đã xác định là tau = 2*pi
tau = 2 * np.pi
t_values = np.linspace(0, 3 * tau, 500) # Vẽ trong 3 chu kỳ để thấy rõ sự lặp lại

# Tính toán giá trị của các hệ số theo thời gian
f_values = f_coeff(t_values, fixed_x_value)
sigma_values = sigma_coeff(t_values, fixed_x_value)

# --- Vẽ biểu đồ ---
plt.figure(figsize=(12, 6))

# Biểu đồ cho hệ số trôi f(t,x)
plt.subplot(1, 2, 1) # 1 hàng, 2 cột, biểu đồ thứ nhất
plt.plot(t_values, f_values, label=f'$f(t, {fixed_x_value})$', color='blue')
plt.title(f'Hệ số trôi $f(t,x)$ theo thời gian $t$ (tại $x={fixed_x_value}$)')
plt.xlabel('Thời gian $t$')
plt.ylabel('$f(t,x)$')
plt.grid(True, linestyle='--', alpha=0.7)
plt.axvline(x=tau, color='gray', linestyle=':', label='Chu kỳ $\\tau$')
plt.axvline(x=2*tau, color='gray', linestyle=':')
plt.legend()

# Biểu đồ cho hệ số khuếch tán sigma(t,x)
plt.subplot(1, 2, 2) # 1 hàng, 2 cột, biểu đồ thứ hai
plt.plot(t_values, sigma_values, label=f'$\sigma(t, {fixed_x_value})$', color='red')
plt.title(f'Hệ số khuếch tán $\sigma(t,x)$ theo thời gian $t$ (tại $x={fixed_x_value}$)')
plt.xlabel('Thời gian $t$')
plt.ylabel('$\sigma(t,x)$')
plt.grid(True, linestyle='--', alpha=0.7)
plt.axvline(x=tau, color='gray', linestyle=':', label='Chu kỳ $\\tau$')
plt.axvline(x=2*tau, color='gray', linestyle=':')
plt.legend()

plt.tight_layout()
plt.show()