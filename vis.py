import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Set seed for reproducibility
random.seed(42)
np.random.seed(42)

def score(target, point):
    """Hedef ile nokta arasındaki Öklid mesafesi"""
    return ((target[0] - point[0])**2 + (target[1] - point[1])**2)**0.5

# Algoritma ve Simülasyon Parametreleri
n_points = 30
max_change = 20
split = n_points // 2
target = [random.uniform(0, 401), random.uniform(0, 401)]

# Ilk popülasyonu rastgele oluştur
points = [[random.uniform(0, 401), random.uniform(0, 401)] for _ in range(n_points)]

best_point, best_score = None, np.inf
iter_count = 1

# Store frame state data for animation
frames_data = []

while best_score >= 0.1 and iter_count <= 200: # safety cap at 200 iterations
    points.sort(key=lambda p: score(target, p))
    best_point = points[0]
    best_score = score(target, best_point)
    best_points = points[:split]

    lines = []
    new_kids = []
    for i in range(split):
        p_a, p_b = random.sample(best_points, 2)
        lines.append(([p_a[0], p_b[0]], [p_a[1], p_b[1]]))
        
        new_kid = [(p_a[0] + p_b[0])/2, (p_a[1] + p_b[1])/2]
        rand_idx = random.randint(0, 1)
        change = random.uniform(-0.9, 0.9) * max_change
        new_kid[rand_idx] += change
        new_kids.append(new_kid)

    frames_data.append({
        'iter': iter_count,
        'best_score': best_score,
        'points': list(points),
        'lines': lines,
        'new_kids': new_kids,
        'best_point': best_point,
        'is_final': False
    })

    points = new_kids + best_points
    iter_count += 1

# Add final state frame (hold for a few frames)
final_frame = {
    'iter': iter_count - 1,
    'best_score': best_score,
    'points': list(points),
    'lines': [],
    'new_kids': [],
    'best_point': best_point,
    'is_final': True
}

# Repeat final frame so gif pauses at the end
for _ in range(15):
    frames_data.append(final_frame)

# Create Plot for Animation
fig, ax = plt.subplots(figsize=(8, 8), dpi=100)

def update(frame_idx):
    ax.clear()
    data = frames_data[frame_idx]
    
    ax.set_xlim(-20, 420)
    ax.set_ylim(-20, 420)
    ax.grid(True, linestyle='--', alpha=0.5)

    if not data['is_final']:
        ax.set_title(f"İterasyon {data['iter']} - En İyi Skor: {data['best_score']:.4f}", fontsize=12)
        
        # Hedef
        ax.scatter(target[0], target[1], color='green', s=150, zorder=5, label='Hedef (Target)')
        
        # Mevcut Popülasyon
        pts_array = np.array(data['points'])
        ax.scatter(pts_array[:, 0], pts_array[:, 1], color='red', s=50, label='Mevcut Popülasyon', zorder=3)
        
        # Çaprazlama Çizgileri
        for line in data['lines']:
            ax.plot(line[0], line[1], 'k--', alpha=0.4, linewidth=1.2)
            
        # Yeni Nesil
        kids_array = np.array(data['new_kids'])
        ax.scatter(kids_array[:, 0], kids_array[:, 1], color='orange', s=60, label='Yeni Nesil (Çocuklar)', zorder=4)
        
    else:
        ax.set_title(f"Simülasyon Bitti! ({data['iter']} İterasyon)\nEn İyi Skor: {data['best_score']:.4f}", color='darkgreen', fontsize=12, fontweight='bold')
        
        # Diğer Noktalar (Saydam)
        other_points = [p for p in data['points'] if p != data['best_point']]
        if other_points:
            other_pts_array = np.array(other_points)
            ax.scatter(other_pts_array[:, 0], other_pts_array[:, 1], color='gray', alpha=0.15, s=40, label='Diğer Noktalar')
            
        # Hedef & Bulunan En İyi Nokta
        ax.scatter(target[0], target[1], color='green', s=180, zorder=5, label='Hedef')
        ax.scatter(data['best_point'][0], data['best_point'][1], color='gold', edgecolor='black', s=200, zorder=6, label='Bulunan En İyi Nokta')

    ax.legend(loc='upper right')

ani = animation.FuncAnimation(fig, update, frames=len(frames_data), interval=400, repeat=True)
gif_filename = 'genetic_algorithm_simulation.gif'
ani.save(gif_filename, writer='pillow', fps=2.5)
plt.close()

print(f"GIF saved successfully: {gif_filename}")