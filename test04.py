import numpy as np
import cv2

image = np.zeros([300, 300, 3], dtype=np.uint8)

cv2.line(image, (100, 200), (250, 250), (255, 0, 0), 2)  # 起点终点颜色粗细
cv2.rectangle(image, (50, 50), (150, 150), (0, 255, 0),5)
cv2.circle(image, (150, 150), 30, (0, 0, 255), 6)
cv2.putText(image, "hello", (100, 50), 0, 1, (255, 255, 255), 5, 1)

cv2.imshow("image", image)
cv2.waitKey()