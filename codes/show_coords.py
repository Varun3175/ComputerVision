# prompt: when a mouse pointer goes to a location, the nearby 20x20 pixel region should be shown in another window. When a point is selected, the coordinates of the image should be displayed
import numpy as np
import cv2

# Load the large image
large_image = cv2.imread('large_image.jpg')

# Create a named window
cv2.namedWindow('Shrunk Image', cv2.WINDOW_NORMAL)

# Set the window size (you can adjust this to shrink or enlarge the displayed image)
shrink_factor = 0.3  # Example shrink factor (30%)
window_width = int(large_image.shape[1] * shrink_factor)
window_height = int(large_image.shape[0] * shrink_factor)
cv2.resizeWindow('Shrunk Image', window_width, window_height)

# Find the background and foreground
gray = cv2.cvtColor(large_image, cv2.COLOR_BGR2GRAY)
ret,thresh1 = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)
inv = cv2.bitwise_not(thresh1)


# Fill the holes
res = inv
contour,hier = cv2.findContours(res,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
for cnt in contour:
    cv2.drawContours(res,[cnt],0,255,-1)

# Display the image

cv2.imshow('Shrunk Image', res)

# Create a window to display the selected region
cv2.namedWindow('Selected Region')

# Define a mouse callback function to view the selected region
def select_region(event, x, y, flags, param):
    # Check if the left mouse button is pressed
    if event == cv2.EVENT_LBUTTONDOWN:
        # Start drawing the rectangle
        global pt1
        pt1 = (x, y)
        print(f'top left: ({x}, {y})')

    # Check if the left mouse button is released
    elif event == cv2.EVENT_LBUTTONUP:
        # End drawing the rectangle
        global pt2
        pt2 = (x, y)

        # Display the selected region in the new window
        selected_region = res[pt1[1]:pt2[1], pt1[0]:pt2[0]]
        zoom = cv2.resize(selected_region, None, fx=1, fy=1, interpolation=cv2.INTER_NEAREST)
        cv2.imshow('Selected Region', zoom)
        height, width = selected_region.shape

        # Print the dimensions
        print(f'Image dimensions: {width}x{height}')
        # Display the coordinates of the selected point
        print(f'bottom right: ({x}, {y})')
        sk_img = skeletonize(zoom)
        cv2.imshow('Shrunk skeleton Image', sk_img)



# Set the mouse callback function
out = cv2.setMouseCallback('Shrunk Image', select_region)


def skeletonize(thick_img):
    thick_img = np.zeros(thick_img.shape, dtype=np.uint8)
    skeleton = thick_img.copy()
    i = 1
    while True:
        temp = skeleton.copy()
        temp = cv2.erode(temp, np.ones((3, 3), np.uint8), iterations=1)
        temp = cv2.dilate(temp, np.ones((3, 3), np.uint8), iterations=1)
        temp = cv2.subtract(skeleton, temp)
        skeleton = cv2.bitwise_or(cv2.subtract(skeleton, temp), cv2.subtract(skeleton, cv2.bitwise_not(temp)))

        if cv2.countNonZero(cv2.subtract(skeleton, temp)) == 0 or i == 102:
            print(i)
            break
        i += 1
    return skeleton

'''
# Set the window size (you can adjust this to shrink or enlarge the displayed image)
cv2.namedWindow('Shrunk skeleton Image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Shrunk skeleton Image', window_width, window_height)
'''

#sk_img = skeletonize(out)




# Wait for a key press
cv2.waitKey(0)
cv2.destroyAllWindows()
