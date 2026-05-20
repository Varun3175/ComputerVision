# prompt: select a region in an image with mouse and show that region in another window

import cv2

# Read the image
img = cv2.imread('result.jpg')

# Create a window to display the image
cv2.namedWindow('Image')

# Define a mouse callback function
def select_region(event, x, y, flags, param):
    # Check if the left mouse button is pressed
    if event == cv2.EVENT_LBUTTONDOWN:
        # Start drawing the rectangle
        global pt1
        pt1 = (x, y)

    # Check if the left mouse button is released
    elif event == cv2.EVENT_LBUTTONUP:
        # End drawing the rectangle
        global pt2
        pt2 = (x, y)

        # Create a new window to display the selected region
        cv2.namedWindow('Selected Region')

        # Crop the selected region from the image
        selected_region = img[pt1[1]:pt2[1], pt1[0]:pt2[0]]
        xs, ys = pt2[1]-pt1[1], pt2[0]-pt1[0]
        re = max(xs, ys)
        zo = 600%re
        zoom = cv2.resize(selected_region, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)

        # Display the selected region in the new window
        cv2.imshow('Selected Region', zoom)

# Set the mouse callback function
cv2.setMouseCallback('Image', select_region)

# Display the image
cv2.imshow('Image', img)

# Wait for a key press
cv2.waitKey(0)

# Destroy the windows
cv2.destroyAllWindows()
