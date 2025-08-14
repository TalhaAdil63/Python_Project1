import cv2

# Change index if needed (0, 1, 2...) for your Logitech webcam
camera_index = 0
cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)  # CAP_DSHOW avoids long delays on Windows

if not cap.isOpened():
    print(f"❌ Cannot open camera with index {camera_index}")
    exit()

print(f"✅ Camera index {camera_index} opened successfully. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break

    cv2.imshow("Camera Test - Press Q to Quit", frame)

    # Exit when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
