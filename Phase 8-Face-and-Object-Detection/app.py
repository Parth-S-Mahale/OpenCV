"""
NOTE: To type a long dash (known as an em dash —), use Option + Shift + Hyphen on a Mac, or press Windows Key + Period (.) to open the special characters menu on Windows
"""

import cv2

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

if face_cascade.empty():
    raise FileNotFoundError("Haar Cascade XML could not be loaded")

print("Starting Webcam...")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    """
    detectMultiScale() — scan & detect face
    1.1 balance, not too slow, blind

    minNeighbors = 5
    """

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    """
    x,y — top = left corner

    (x+w, y+h)

    face = [
    (100, 150, 80, 80) face—1
    (250, 130, 90, 90) face—2
    ]
    x — how far from left
    y — how far from top
    w — width of face
    h — height of face
    """

    cv2.imshow("Webcam Face Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Closing Webcam...")
        break

cap.release()
cv2.destroyAllWindows()