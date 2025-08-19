import pandas as pd
import numpy as np
import math
from pathlib import Path

def compute_release_angle_from_csv(
    csv_path: str,
    fps: float = 30.0,
    meters_per_pixel: float = 0.00114155251,
    release_frame: int=374 ,
    window_frames: int = 5,
    columns_hint: dict | None = None,
):
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(csv_path)

    df = pd.read_csv(csv_path)

    # --- normalize column names ---
    if columns_hint:
        df = df.rename(columns=columns_hint)
    else:
        if {'Frame','X_center_px','Y_center_px'}.issubset(df.columns):
            df = df.rename(columns={'Frame':'frame','X_center_px':'x','Y_center_px':'y'})
        elif {'frame','x','y'}.issubset(df.columns):
            pass
        else:
            raise ValueError(
                "CSV must contain either (frame,x,y) or (Frame,X_center_px,Y_center_px), "
                "or pass columns_hint mapping."
            )

    # --- select the small window starting at release ---
    mask = (df['frame'] >= release_frame) & (df['frame'] < release_frame + window_frames)
    win = df.loc[mask].copy().sort_values('frame')
    if len(win) < max(3, min(window_frames, 3)):
        raise ValueError(f"Not enough points in window (got {len(win)}). "
                         f"Check release_frame/window_frames.")

    # --- time vector ---
    t = (win['frame'] - release_frame).to_numpy() / float(fps)

    # --- pixels -> meters; flip y so up is positive ---
    x_m = win['x'].to_numpy() * meters_per_pixel
    y_m_up = (-win['y'].to_numpy()) * meters_per_pixel

    # --- least-squares fit ---
    A = np.vstack([t, np.ones_like(t)]).T
    ax, bx = np.linalg.lstsq(A, x_m, rcond=None)[0]
    ay, by = np.linalg.lstsq(A, y_m_up, rcond=None)[0]

    vx, vy = float(ax), float(ay)
    speed = math.hypot(vx, vy)
    angle_deg = math.degrees(math.atan2(vy, vx))

    return {
        "vx_m_s": vx,
        "vy_m_s": vy,
        "speed_m_s": speed,
        "angle_deg": angle_deg,
        "points_used": len(win),
        "frames_used": win['frame'].tolist()
    }

if __name__ == "__main__":
    csv_path = "javelin_points.csv"  # your CSV file
    fps = 30.0
    meters_per_pixel = 0.00114155251
    release_frame = 374
    window_frames = 5

    result = compute_release_angle_from_csv(
        csv_path, fps, meters_per_pixel, release_frame, window_frames
    )

    print(f"Initial speed: {result['speed_m_s']:.2f} m/s")
    print(f"Release angle: {result['angle_deg']:.2f}°")
    print(f"vx: {result['vx_m_s']:.2f} m/s, vy: {result['vy_m_s']:.2f} m/s")
    print(f"Frames used: {result['frames_used']}")
