import cv2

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

# Get the bounding rectangle of the largest contour
x, y, w, h = cv2.boundingRect(largest_contour)

# Display the bounding rectangle on the image
cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)


# Calculate width of the bounding rectangle
width = w

# Display the image with bounding rectangle
name = 'Image with Bounding Rectangle'
cv2.namedWindow(name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(name, 600, 500)
cv2.imshow(name, image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Print the width of the foreground object
print("Width of the foreground object across the image:", width)
