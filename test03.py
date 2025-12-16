import cv2

image = cv2.imread("opencv_logo.jpg")

crop = image[10:170, 40:200]   # 先横行，后纵列，先指定竖直方向的范围(行数)，再指定宽度(列数)

cv2.imshow("crop", crop)
cv2.waitKey()
