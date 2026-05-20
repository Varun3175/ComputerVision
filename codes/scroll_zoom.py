import cv2

# Read the image
image = cv2.imread('large_image_small.png')

# Define the initial zoom level and maximum zoom level
zoom_level = 1.0
max_zoom_level = 3.0
zoom_step = 0.1  # Adjust zoom step as needed

# Define the window name
window_name = 'Zoomed Image'

# Define mouse callback function
def zoom_image(event, x, y, flags, param):
    global zoom_level

    if event == cv2.EVENT_MOUSEWHEEL:
        if flags > 0:
            # Zoom in
            zoom_level = min(zoom_level + zoom_step, max_zoom_level)
        else:
            # Zoom out
            zoom_level = max(zoom_level - zoom_step, 1.0)

        # Get the size of the zoomed-in region
        h, w = image.shape[:2]
        zoomed_h, zoomed_w = int(h * zoom_level), int(w * zoom_level)

        # Calculate the region of interest (ROI) centered around the mouse cursor
        roi_x = max(0, int(x - zoomed_w / 2))
        roi_y = max(0, int(y - zoomed_h / 2))
        roi_x_end = min(w, roi_x + zoomed_w)
        roi_y_end = min(h, roi_y + zoomed_h)

        # Get the zoomed-in portion of the image
        zoomed_image = image[roi_y:roi_y_end, roi_x:roi_x_end]

        # Resize the zoomed-in image to the original size for display
        zoomed_image_display = cv2.resize(zoomed_image, (w, h))

        # Display the zoomed-in image
        cv2.imshow(window_name, zoomed_image_display)

# Create a window and bind the mouse callback function
cv2.namedWindow(window_name)
cv2.setMouseCallback(window_name, zoom_image)

# Display the original image
cv2.imshow(window_name, image)

# Wait for the user to close the window
cv2.waitKey(0)
cv2.destroyAllWindows()
