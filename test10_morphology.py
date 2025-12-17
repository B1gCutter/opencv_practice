import cv2
import numpy as np

gray = cv2.imread("opencv_logo.jpg", cv2.IMREAD_GRAYSCALE)

_, binary = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)    #使用反向阈值，把背景变为黑色，图像变为白色
kernal = np.ones((5, 5), np.uint8)  #定义一个操作核，用这个操作核来腐蚀图像

erosion = cv2.erode(binary, kernal)     # 腐蚀
dilation = cv2.dilate(binary, kernal)   # 膨胀

cv2.imshow("binary", binary)
cv2.imshow("erosion", erosion)
cv2.imshow("dilation", dilation)

cv2.waitKey()