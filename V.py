import cv2
import os
import shutil

filename = r"C:\Users\pc123\OneDrive\Desktop\Video\WhatsApp Video 2025-11-21 at 8.33.58 PM.mp4"

if os.path.exists("output"):
    shutil.rmtree("output")

os.makedirs("output")

cap = cv2.VideoCapture(filename)
count = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("window-name", frame)
    cv2.imwrite("./output/frame_%s.jpg" % count, frame)
    count += 1

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()