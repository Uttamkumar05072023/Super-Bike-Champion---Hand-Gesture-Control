import cv2
import mediapipe as mp
import webbrowser
import pyautogui

try:
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    with mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.6, min_tracking_confidence=0.6) as hands:

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            cap = cv2.VideoCapture(1)
        if not cap.isOpened():
            raise Exception("Camera not found!")

        # Reduce camera resolution and frame rate for better performance
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 480)  # camera window width
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 360) # camera window height
        cap.set(cv2.CAP_PROP_FPS, 30) # frame rate

        # Opening the game URL
        webbrowser.open("https://poki.com/en/g/super-bike-the-champion")

        while cap.isOpened():
            r,frame = cap.read()
            if r:
                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                try:
                    hands_info = hands.process(rgb)
                    if hands_info.multi_hand_landmarks:
                        for landmarks in hands_info.multi_hand_landmarks:
                            mp_drawing.draw_landmarks(frame, landmarks, mp_hands.HAND_CONNECTIONS)
                            h,w,c = frame.shape
                            x1,y1 = int(landmarks.landmark[8].x * w), int(landmarks.landmark[8].y * h)
                            x2,y2 = int(landmarks.landmark[12].x * w), int(landmarks.landmark[12].y * h)
                            x3,y3 = int(landmarks.landmark[16].x * w), int(landmarks.landmark[16].y * h)
                            x4,y4 = int(landmarks.landmark[20].x * w), int(landmarks.landmark[20].y * h)
                            x5,y5 = int(landmarks.landmark[0].x * w), int(landmarks.landmark[0].y * h)
                            
                            distance1 = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
                            distance2 = ((x3 - x4) ** 2 + (y3 - y4) ** 2) ** 0.5
                            distance3 = ((x5 - x2) ** 2 + (y5 - y2) ** 2) ** 0.5
                            
                            if distance3 > 210:
                                pyautogui.keyDown("up")
                                cv2.putText(frame, "Accelerate", (50, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                            elif distance3 < 80:
                                pyautogui.keyDown("down")
                                cv2.putText(frame, "Break", (50, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                            else:
                                pass

                            if (distance1 > 50 and distance2 > 50) or (distance1 < 50 and distance2 < 50):
                                pass
                            elif distance1 > 50:
                                pyautogui.keyDown("left")
                                cv2.putText(frame, "Turn Left", (50, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                            elif distance2 > 50:
                                pyautogui.keyDown("right")
                                cv2.putText(frame, "Turn Right", (50, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                            pyautogui.keyUp("down")
                            pyautogui.keyUp("up")
                            pyautogui.keyUp("left")
                            pyautogui.keyUp("right")

                except Exception as e:
                    print(f"Error processing hands: {e}")

                cv2.imshow("Hand Tracking", frame)
                if cv2.waitKey(30) & 0xff == ord("p"):
                    break
            else:
                break
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    try:
        cap.release()
        cv2.destroyAllWindows()
    except:
        pass