import cv2
import math

video_path = "hello2.mp4"
calibration_frame = 10 # frame where the 1m distance is visible

cap = cv2.VideoCapture(video_path)
cap.set(cv2.CAP_PROP_POS_FRAMES, calibration_frame)
ret, frame = cap.read()
if not ret:
    print("Cannot read frame")
    exit()

points = []

def click_event(event, x, y, flags, param):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        print(f"Clicked: ({x}, {y})")
        if len(points) == 2:
            dx = points[1][0] - points[0][0]
            dy = points[1][1] - points[0][1]
            pixel_distance = math.sqrt(dx**2 + dy**2)
            print(f"Pixel distance for 1 meter: {pixel_distance:.2f} px")
            meters_per_pixel = 1 / pixel_distance
            print(f"Meters per pixel: {meters_per_pixel:.6f} m/px")

cv2.imshow("Click two points (1m apart)", frame)
cv2.setMouseCallback("Click two points (1m apart)", click_event)
cv2.waitKey(0)
cv2.destroyAllWindows()
cap.release()
