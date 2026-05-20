import cv2
import numpy as np

drawing = False


def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing, d

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.rectangle(image, (ix, iy), (x, y), (0, 255, 0), -1)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        d = cv2.rectangle(image, (ix, iy), (x, y), (0, 255, 0), -1)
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


def main():
    global image
    image = cv2.imread('skeleton_image.png')
    # im_rgb = cv2.merge([image, image, image])
    print(image.shape)
    d = clean_image(image)
    print("shape of d is ", d.shape)
    cv2.imwrite('cleaned_skel.jpg', d)


if __name__ == "__main__":
    main()
