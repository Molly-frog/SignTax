import cv2

# Read image
img = cv2.imread("images/pfp.png")
print(type(img))

# Write image
# cv2.imwrite("images/pfp_out.png", img)

# Visualize image

cv2.imshow("image", img)
# waiting until youpress a random key
cv2.waitKey(0)