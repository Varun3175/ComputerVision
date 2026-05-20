import cv2
import numpy as np
s = cv2.imread('vertical.jpg')
#cv2.imshow('name', s)
#cv2.waitKey(0)
d = cv2.resize(s,(800,600))
#cropped = d[100:550,100:700]
gray = cv2.cvtColor(d, cv2.COLOR_BGR2GRAY)
ret,thresh1 = cv2.threshold(gray,107,255,cv2.THRESH_BINARY)
cv2.imshow('after_thresh', thresh1)
cv2.waitKey(0)
inv = cv2.bitwise_not(thresh1)
cv2.imshow('after inversion', inv)
cv2.waitKey(0)
cv2.imwrite('result.jpg', inv)
kernel = np.ones((5,5),np.uint8)
image = cv2.dilate(inv,kernel)
cv2.imshow('after_dilation', image)
cv2.waitKey(0)
