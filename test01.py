import cv2

print(cv2.getVersionString())

image = cv2.imread("Pythonlearningpath2024.png")
print(image.shape)

cv2.imshow("window", image)
cv2.waitKey()