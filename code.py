import random
import numpy as np

def score(target, point):
    return ((target[0] - point[0])**2 + (target[1] - point[1])**2)** 0.5

n_points = 10
max_change = 20
split = n_points // 2

target = [30, 40]
points = []

for p in range(n_points):
    points.append([random.uniform(0, 101), random.uniform(0, 101)])

best_point, best_score = None, np.inf

iter = 1
while best_score >= 0.1:
    points.sort(key=lambda p: score(target, p))
    
    best_point = points[0]
    best_score = score(target, best_point)

    best_points = points[:split]

    new_kids = []
    for i in range(split):
        # En iyi noktalardan 2 ebeveyn rastgele seçilir
        p_a, p_b = random.sample(best_points, 2)
        new_kid = [(p_a[0] + p_b[0])/2, (p_a[1] + p_b[1])/2]

        # Mutasyon
        rand_idx = random.randint(0, 1)
        change = random.uniform(-0.9, 0.9) * max_change
        new_kid[rand_idx] += change
        new_kids.append(new_kid)

    points = new_kids + best_points
    print(f"iter {iter}: En iyi nokta: {best_point}, Skor: {best_score:.4f}")
    iter += 1

print(" --- Simülasyon Bitti --- ")
print(f"Bulunan en iyi nokta: {best_point}")
print(f"Hedefe olan mesafe (skor): {best_score:.4f}")