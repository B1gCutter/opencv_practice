import cv2

image = cv2.imread("opencv_logo.jpg")

cv2.imshow("blue", image[:, :, 0])      # image是numpy里面的一个三维数组[行, 列, 通道]，
cv2.imshow("green", image[:, :, 1])     # opencv里面的颜色顺序为BGR
cv2.imshow("red", image[:, :, 2])

grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 彩色和灰度图像变换算法，把三个彩色通道的图像加权平均得到灰度图
cv2.imshow("grey", grey)

cv2.waitKey()