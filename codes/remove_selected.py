import cv2
import numpy as np

# Global variables
drawing = False  # True if mouse is pressed
ix, iy = -1, -1  # Starting coordinates of the rectangle

# Mouse callback function
def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing, d

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.rectangle(img, (ix, iy), (x, y), (0, 255, 0), -1)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        d = cv2.rectangle(img, (ix, iy), (x, y), (0, 255, 0), -1)
        # Convert the image to HSV color space
        hsv_image = cv2.cvtColor(d, cv2.COLOR_BGR2HSV)

        # Define the range of green color in HSV
        lower_green = np.array([40, 40, 40])
        upper_green = np.array([80, 255, 255])

        # Threshold the HSV image to get only green colors
        mask = cv2.inRange(hsv_image, lower_green, upper_green)

        # Set the green pixels to black in the original BGR image
        d[mask == 255] = [0, 0, 0]
        print(d.shape)
        print("x values are ",ix,x,"y values are ",iy,y)


# Read the image
img = cv2.imread('skeleton_image.png')

# Create a window and bind the function to the window
cv2.namedWindow('image', cv2.WINDOW_NORMAL)
window_width = int(img.shape[1] * 0.5)
window_height = int(img.shape[0] * 0.5)
cv2.resizeWindow('image', window_width, window_height)
cv2.imshow('image', img)
cv2.setMouseCallback('image', draw_rectangle)

# Main loop
while True:
    cv2.imshow('image', img)
    k = cv2.waitKey(1) & 0xFF
    if k == ord('q'):  # Press 'q' to exit
        break
cv2.imshow('Noise removed image',d)
cv2.waitKey(0)
cv2.destroyAllWindows()
