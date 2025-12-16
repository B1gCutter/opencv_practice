# 梯度算法
import cv2

gray = cv2.imread("opencv_logo.jpg", cv2.IMREAD_GRAYSCALE)

laplacian = cv2.Laplacian(gray, cv2.CV_64F)
canny = cv2.Canny(gray, 100, 200)    # 梯度大于200，明暗变化足够强烈，说明是边缘，小于100不是边缘，100-200内待定，若和其他边缘相连，则可以判断为边缘





cv2.imshow("gray", gray)
cv2.imshow("laplacian", laplacian)
cv2.imshow("canny", canny)


cv2.waitKey()