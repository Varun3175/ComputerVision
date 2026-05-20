import cv2
import numpy as np

# Read the image
image = cv2.imread('test2.png')

# Convert the image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Threshold the image to create a binary image
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Find contours of the foreground object
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Find the largest contour (assuming it's the foreground object)
largest_contour = max(contours, key=cv2.contourArea)

# Find the minimum area bounding rectangle of the largest contour
rect = cv2.minAreaRect(largest_contour)
box = cv2.boxPoints(rect)
box = np.intp(box)

# Draw the quadrilateral bounding box on the image
cv2.drawContours(image, [box], 0, (0, 255, 0), 2)

# Display the image with the bounding box
name = 'Image with Quadrilateral Bounding Box'
cv2.namedWindow(name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(name, 600, 500)
cv2.imshow(name, image)
cv2.waitKey(0)
cv2.destroyAllWindows()
