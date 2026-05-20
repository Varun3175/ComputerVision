# prompt: draw a measurement line using opencv

import cv2
import numpy as np

# Read the image
img = cv2.imread('Segment.jpeg')

# Create a window to display the image
cv2.namedWindow('Image')

# Define a mouse callback function
def draw_line(event, x, y, flags, param):
    # Check if the left mouse button is pressed
    if event == cv2.EVENT_LBUTTONDOWN:
        # Start drawing the line
        global pt1
        pt1 = (x, y)

    # Check if the left mouse button is released
    elif event == cv2.EVENT_LBUTTONUP:
        # End drawing the line
        global pt2
        pt2 = (x, y)

        # Draw the line on the image
        cv2.line(img, pt1, pt2, (0, 255, 0), 2)
        print(f'point 1 {pt1} and point 2 {pt2}')
        cv2.imshow('after line', img)

# Set the mouse callback function
cv2.setMouseCallback('Image', draw_line)

# Display the image
cv2.imshow('Image', img)

# Wait for a key press
cv2.waitKey(0)

# Destroy the windows
cv2.destroyAllWindows()
