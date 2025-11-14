import cv2
import numpy as np

# 1. Initialize webcam
cap = cv2.VideoCapture(0)

# 2. Load Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

while True:
    # 3. Capture a frame from the webcam
    ret, frame = cap.read()

    # 4. Convert frame to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # 5. Detect faces using Haar Cascade
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # 6. Apply Gaussian blur to the background while keeping detected faces clear
    for (x, y, w, h) in faces:
        # Extract the face region
        face_roi = frame[y:y+h, x:x+w]

        # Create mask to preserve the face region unblurred
        mask = np.zeros_like(frame)
        mask[y:y+h, x:x+w] = 1

        # Apply Gaussian blur to the whole frame
        blurred = cv2.GaussianBlur(frame, (51, 51), 0)

        # Combine blurred background with the original face region
        frame = np.where(mask == 1, frame, blurred)

        # Draw a rectangle around the detected face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # 7. Display the result
    cv2.imshow('Face Detection', frame)

    # Press 'q' to quit the program
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release webcam resources
cap.release()
cv2.destroyAllWindows()

