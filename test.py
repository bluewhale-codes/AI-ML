import cv2

# === 1. Load video ===
video_path = "videoplayback.mp4"  # Change to your video file name
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# === 2. Get FPS and total frames ===
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
duration = total_frames / fps

print(f"Video FPS: {fps}")
print(f"Total Frames: {total_frames}")
print(f"Duration: {duration:.2f} seconds")

# === 3. Preview video & jump to frame ===
print("Press 'n' to go to next frame, 'q' to quit.")

frame_number = 0
while True:
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
    ret, frame = cap.read()
    if not ret:
        break

    # ✅ Show frame number on the video
    cv2.putText(frame, f"Frame: {frame_number}", (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Video Preview", frame)
    key = cv2.waitKey(0) & 0xFF

    if key == ord('n'):  # next frame
        frame_number += 1
    elif key == ord('q'):  # quit
        break

cap.release()
cv2.destroyAllWindows()
