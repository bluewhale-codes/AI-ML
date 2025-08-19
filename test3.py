import pandas as pd
import math

# === 1. Load CSV ===
csv_file = "javelin_points.csv"
df = pd.read_csv(csv_file)

# === 2. Calibration ===
# Example: two points you know are 2 meters apart in the video
# Suppose you measured px_distance = 250 pixels
real_distance_m = 1
px_distance = 876
m_per_px = real_distance_m / px_distance
print(f"Meters per pixel: {m_per_px:.4f} m/px")

# === 3. Compute speeds ===
fps = 60  # replace with your video's FPS
dt = 1 / fps

# Convert pixel coordinates to meters
df['x_m'] = df['x'] * m_per_px
df['y_m'] = df['y'] * m_per_px

# Compute displacement between consecutive frames
speeds = []
for i in range(1, len(df)):
    dx = df.loc[i, 'x_m'] - df.loc[i-1, 'x_m']
    dy = df.loc[i, 'y_m'] - df.loc[i-1, 'y_m']
    v = math.sqrt(dx**2 + dy**2) / dt
    speeds.append(v)

# Average speed over first few frames (release speed)
release_speed = sum(speeds) / len(speeds)
print(f"Estimated release speed: {release_speed:.2f} m/s ({release_speed*3.6:.1f} km/h)")
