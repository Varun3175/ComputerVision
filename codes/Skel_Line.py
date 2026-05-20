import cv2
import numpy as np
#import rem_select_fn


def scaled_window(name, image, scaling_factor):
    # Create a named window
    cv2.namedWindow(name, cv2.WINDOW_NORMAL)
    # Set the window size (you can adjust this to shrink or enlarge the displayed image)
    shrink_factor = scaling_factor  # Example shrink factor (30%)
    window_width = int(image.shape[1] * shrink_factor)
    window_height = int(image.shape[0] * shrink_factor)
    cv2.resizeWindow(name, window_width, window_height)
    cv2.imshow(name, image)


# Perform skeletonization
def skeletonize(binary_image):
    print("Started skeletonizing")
    size = np.size(binary_image)
    skel = np.zeros(binary_image.shape, np.uint8)
    element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    done = False

    while not done:
        eroded = cv2.erode(binary_image, element)
        temp = cv2.dilate(eroded, element)
        temp = cv2.subtract(binary_image, temp)
        skel = cv2.bitwise_or(skel, temp)
        binary_image = eroded.copy()

        zeros = size - cv2.countNonZero(binary_image)
        done = zeros == size
    print("Ended skeletonizing")
    return skel


def remove_outliers(image):
    # Perform morphological opening to remove small white regions (noise)
    kernel = np.ones((8, 8), np.uint8)
    filtered_image = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)
    return filtered_image


drawing = False


def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing, d

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.rectangle(sk_rgb, (ix, iy), (x, y), (0, 255, 0), -1)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        d = cv2.rectangle(sk_rgb, (ix, iy), (x, y), (0, 255, 0), -1)
        # Convert the image to HSV color space
        hsv_image = cv2.cvtColor(d, cv2.COLOR_BGR2HSV)

        # Define the range of green color in HSV
        lower_green = np.array([40, 40, 40])
        upper_green = np.array([80, 255, 255])

        # Threshold the HSV image to get only green colors
        mask = cv2.inRange(hsv_image, lower_green, upper_green)

        # Set the green pixels to black in the original BGR image
        d[mask == 255] = [0, 0, 0]


def clean_image(image):
    cv2.namedWindow('perform cleaning', cv2.WINDOW_NORMAL)
    cv2.resizeWindow('perform cleaning', 500, 600)
    cv2.imshow('perform cleaning', image)
    cv2.setMouseCallback('perform cleaning', draw_rectangle)

    while True:
        cv2.imshow('perform cleaning', image)
        k = cv2.waitKey(1) & 0xFF
        if k == ord('q'):  # Press 'q' to exit
            return d



def line_Ransac(image):
    # Find white points (foreground pixels) in the binary image
    white_points = np.argwhere(image == 255)

    # Define RANSAC parameters
    num_iterations = 1000  # Number of iterations
    threshold_distance = 5  # Threshold distance for considering a point as an inlier

    # Perform RANSAC to fit a line to the white points
    best_model = None
    max_inlier_count = 0
    for _ in range(num_iterations):
        # Randomly select 2 points to fit a line
        sample_indices = np.random.choice(white_points.shape[0], 2, replace=False)
        sample_points = white_points[sample_indices]

        # Fit a line to the selected points
        vx, vy, x, y = cv2.fitLine(sample_points, cv2.DIST_L2, 0, 0.01, 0.01)

        # Compute distances from all points to the line
        distances = np.abs((vx * (white_points[:, 0] - x) + vy * (white_points[:, 1] - y)) / np.sqrt(vx ** 2 + vy ** 2))

        # Count inliers (points with distance below threshold)
        inliers = white_points[distances < threshold_distance]
        inlier_count = len(inliers)

        # Update best model if this model has more inliers
        if inlier_count > max_inlier_count:
            best_model = (vx, vy, x, y)
            max_inlier_count = inlier_count

    # Draw the fitted line on a blank image
    line_image = np.zeros_like(image)
    vx, vy, x, y = best_model
    rows, cols = line_image.shape[:2]
    y1 = int((-x * vy / vx) + y)
    y2 = int(((cols - x) * vy / vx) + y)
    cv2.line(line_image, (0, y1), (cols - 1, y2), 255, 6)

    # Remove all other white patches using the line as a mask
    result_image = cv2.bitwise_and(image, line_image)

    return image


def line_eq(image):
    # Find white points (foreground pixels) in the binary image
    print("Started getting line equation")
    white_points = np.argwhere(image == 255)

    x = white_points[:, 1]
    y = white_points[:, 0]

    # Perform linear regression
    # Fit a line y = mx + b to the points
    A = np.vstack([x, np.ones(len(x))]).T
    m, b = np.linalg.lstsq(A, y, rcond=None)[0]

    # Print the equation of the fitted line
    print("Equation of the fitted line: y = {:.2f}x + {:.2f}".format(m, b))
    print("Ended getting line equation")
    return m, b


# Function to draw a line on the image using a line equation y = mx + b
def draw_line(image, m, b, color=(255, 255, 255), thickness=6):
    print("Started drawing line")
    height, width = image.shape[:2]

    # Calculate the endpoints of the line
    x1 = 0
    y1 = int(m * x1 + b)
    x2 = width - 1
    y2 = int(m * x2 + b)
    # Draw the line on the image
    cv2.line(image, (x1, y1), (x2, y2), color, thickness)
    # cv2.imshow('Image after line', image)
    # cv2.waitKey(0)
    print("Ended drawing line")
    return image


def main():
    # Read the binary image
    print("Started main")
    image = cv2.imread('large_image.jpg', cv2.IMREAD_GRAYSCALE)
    ret, thresh1 = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)
    binary_image = cv2.bitwise_not(thresh1)

    # Fill the holes
    contour, hier = cv2.findContours(binary_image, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contour:
        cv2.drawContours(binary_image, [cnt], 0, 255, -1)

    # Display the Binary Image
    scaled_window('binary image', binary_image, scaling_factor=0.2)
    cv2.imwrite('binary_image.png', binary_image)

    skeleton = skeletonize(binary_image)
    cv2.imwrite('skeleton_image.png', skeleton)
    scaled_window('Skeleton Image', skeleton, 0.2)
    print('skeleton image size is ', skeleton.shape)
    global sk_rgb
    sk_rgb = cv2.merge([skeleton, skeleton, skeleton])
    cl_img = clean_image(sk_rgb)
    # olr_ransac = line_Ransac(skeleton)
    # scaled_window('Outlier removed from skeleton by RANSAC', olr_ransac, 0.5)

    m, b = line_eq(cl_img)
    image_with_line = draw_line(cl_img, m, b)
    scaled_window('Image with line', image_with_line, 0.2)
    cv2.waitKey(0)
    print("Ended main")


if __name__ == "__main__":
    main()
