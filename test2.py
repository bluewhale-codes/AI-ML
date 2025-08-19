import cv2
import csv

video_path = "videoplayback.mp4"   # your video file
release_frame = 374        # <-- change this to the release frame number from Step 1
output_csv = "javelin_points.csv"

cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)

points = []  # will store (frame_number, x, y)

def click_event(event, x, y, flags, param):
    """Callback for mouse clicks"""
    global points, current_frame_num
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((current_frame_num, x, y))
        print(f"Frame {current_frame_num}: ({x}, {y})")

current_frame_num = release_frame

while True:
    cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame_num)
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Click on javelin tip (Press 'n' for next, 'q' to quit)", frame)
    cv2.setMouseCallback("Click on javelin tip (Press 'n' for next, 'q' to quit)", click_event)

    key = cv2.waitKey(0) & 0xFF
    if key == ord('n'):
        current_frame_num += 1  # go to next frame
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Save points to CSV
with open(output_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["frame", "x", "y"])
    writer.writerows(points)

print(f"Saved {len(points)} points to {output_csv}")
