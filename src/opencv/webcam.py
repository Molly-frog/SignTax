import cv2

# Read webcam
webcam = cv2.VideoCapture(0)

# Visualize webcam

while True:
    ret, frame = webcam.read()

    if not ret:
        break

    flipped_frame = cv2.flip(frame, 1)

    cv2.imshow('frame', flipped_frame)
    

    if cv2.waitKey(40) & 0xFF == ord('q'):
        break

webcam.release()
cv2.destroyAllWindows()