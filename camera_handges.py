import cv2
import mediapipe as mp
import pyautogui

# Initialize MediaPipe Hands.
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.6)
# For drawing landmarks (optional).
mp_draw = mp.solutions.drawing_utils

# Get screen size for mapping.
screen_w, screen_h = pyautogui.size()
cam_index = 0  # change if needed after testing camera indices
cap = cv2.VideoCapture(cam_index)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)  # mirror image
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        # Use the first detected hand
        hand_landmarks = results.multi_hand_landmarks[0]
        # (Optional) Draw landmarks on frame for debugging
        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        # Get normalized landmark (0-1) for index finger tip (landmark 8)
        index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
        x_norm = index_tip.x
        y_norm = index_tip.y
        # Map to screen coordinates
        x_screen = int(x_norm * screen_w)
        y_screen = int(y_norm * screen_h)
        # Move the mouse
        pyautogui.moveTo(x_screen, y_screen)
    
    cv2.imshow("Hand Tracking", frame)
    if cv2.waitKey(1) == 27:  # press Esc to quit
        break

cap.release()
cv2.destroyAllWindows()
