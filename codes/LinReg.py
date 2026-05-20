#apply linear regression to the points present in binary image
import cv2
import numpy as np

# Read the binary image
binary_image = cv2.imread('test.png', cv2.IMREAD_GRAYSCALE)
bin = cv2.bitwise_not(binary_image)

cv2.imshow('image', bin)
def line_eq(image):

    # Find white points (foreground pixels) in the binary image
    white_points = np.argwhere(image == 255)
    print('White points shape is ', white_points.shape)
    # Extract x and y coordinates of the white points
    x = white_points[:, 1]
    y = white_points[:, 0]

    # Perform RANSAC linear regression
    model, inliers = cv2.RANSAC(np.expand_dims(x, axis=1), np.expand_dims(y, axis=1), 1, 100)

    # Get the parameters of the fitted line
    m = model[0, 0]
    b = model[1, 0]

    # Print the equation of the fitted line
    print("Equation of the fitted line: y = {:.2f}x + {:.2f}".format(m, b))

    return m,b
# Function to draw a line on the image using a line equation y = mx + b
def draw_line(image, m, b, color=(255, 255, 255), thickness=5):
    height, width = image.shape[:2]

    # Calculate the endpoints of the line
    x1 = 0
    y1 = int(m * x1 + b)
    x2 = width - 1
    y2 = int(m * x2 + b)

    # Draw the line on the image
    cv2.line(image, (x1, y1), (x2, y2), color, thickness)
    cv2.imshow('Image after line', image)
    cv2.waitKey(0)


print('Shape of binary image', bin.shape)
m, b = line_eq(bin)
draw_line(bin, m, b)