import cv2

# Read video
vid = cv2.VideoCapture("images/madi.mov")

# Visualize Video
ret = True

while ret:
    # When the vid is playing ret would be true bc we have frames left
    # It turns false when the vid ends
    ret, frame = vid.read()

    if ret:
        cv2.imshow("frame", frame)
        cv2.waitKey(40)

vid.release()
cv2.destroyAllWindows()
