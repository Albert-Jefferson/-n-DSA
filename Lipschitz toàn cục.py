import numpy as np
import matplotlib.pyplot as plt

# 1. Định nghĩa các hệ số trôi (drift) và khuếch tán (diffusion) của SDE
def f(t, x):
    """Hệ số trôi f(t, X(t)) = -X(t)(sin^2 t + 1)"""
    return -x * (np.sin(t)**2 + 1)

def sigma(t, x):
    """Hệ số khuếch tán sigma(t, X(t)) = 0.1 * sqrt(1 + X(t)^2) * cos t"""
    return 0.1 * np.sqrt(1 + x**2) * np.cos(t)

# 2. Thiết lập các tham số mô phỏng
T = 20.0       # Tổng thời gian mô phỏng
dt = 0.01      # Kích thước bước thời gian
num_steps = int(T / dt) # Tổng số bước mô phỏng
t_values = np.linspace(0, T, num_steps) # Mảng các giá trị thời gian

num_paths = 5  # Số lượng đường đi nghiệm cần mô phỏng
initial_conditions = [-5.0, -2.0, 0.0, 2.0, 5.0] # Các điều kiện ban đầu khác nhau

# 3. Cài đặt biểu đồ
plt.figure(figsize=(12, 7))
plt.title('Minh họa sự tồn tại toàn cục của nghiệm SDE\n(Kết luận từ điều kiện Lipschitz toàn cục)', fontsize=14)
plt.xlabel('Thời gian $t$ (giây)', fontsize=12)
plt.ylabel('Giá trị $X(t)$', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.axhline(0, color='gray', linestyle=':', linewidth=0.8) # Thêm đường tham chiếu tại X=0

# 4. Mô phỏng và vẽ các đường đi nghiệm
for i, X0 in enumerate(initial_conditions):
    X = np.zeros(num_steps)
    X[0] = X0 # Gán điều kiện ban đầu

    # Áp dụng phương pháp Euler-Maruyama
    for j in range(num_steps - 1):
        # Bước nhảy của quá trình Wiener (dW)
        dW = np.random.normal(loc=0.0, scale=np.sqrt(dt)) 
        
        # Cập nhật giá trị X(t)
        X[j+1] = X[j] + f(t_values[j], X[j]) * dt + sigma(t_values[j], X[j]) * dW

    plt.plot(t_values, X, label=f'$X_0$ = {X0}', alpha=0.8, linewidth=1.5)

plt.legend(title='Điều kiện ban đầu', loc='upper right', fontsize=10)
plt.ylim(-6, 6) # Đặt giới hạn cho trục Y để dễ quan sát, cho thấy nghiệm không bùng nổ
plt.tight_layout()
plt.show()