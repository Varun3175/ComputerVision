import cv2
import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sg

def draw_bounding_box(image, points):
    # Convert points to integers
    points = [(int(x), int(y)) for x, y in points]

    # Draw bounding box
    cv2.rectangle(image, points[0], points[1], (0, 255, 0), 2)

    # Display the image with bounding box
    cv2.namedWindow('Bounding Box', cv2.WINDOW_NORMAL)
    cv2.resizeWindow('Bounding Box', (500,600))
    cv2.imshow('Bounding Box', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
def lin_reg(signal_f):
    y = np.array(signal_f)
    x = np.arange(len(signal_f))

    coefficients = np.polyfit(x, y, 1)
    slope, intercept = coefficients
    # Fit line equation
    line = slope * x + intercept

    return x, y, line, slope, intercept

def find_borders(image_f):
    # Initialize an array to store the width of foreground for each row
    foreground_widths = []
    left = []
    right = []
    # Get the height and width of the image
    height, width = image_f.shape
    # Iterate over each row
    for row in range(height):
        # Get the row of the binary image
        row_data = image_f[row, :]

        # Find the indices where the foreground pixels occur in the row
        foreground_indices = np.where(row_data == 255)[0]

        # Calculate the width of foreground for the current row
        if len(foreground_indices) > 0:
            row_width = foreground_indices[-1] - foreground_indices[0] + 1
        else:
            row_width = 0

        # Append the width to the list
        left.append(foreground_indices[0])
        right.append(foreground_indices[-1])
        foreground_widths.append(row_width)

    return left, right


def main():
    # Read image in grayscale
    image = cv2.imread('transformed_image.png', cv2.IMREAD_GRAYSCALE)
    ret, thresh1 = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)
    #binary_image = thresh1[250:4300,:]
    binary_image = thresh1
    binary_image = cv2.bitwise_not(binary_image)
    height, width = binary_image.shape

    # Fill the holes
    contour, hier = cv2.findContours(binary_image, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contour:
        cv2.drawContours(binary_image, [cnt], 0, 255, -1)


    plt.figure(1)
    plt.imshow(binary_image)
    cv2.imwrite('Mar3.png', binary_image)

    left, right = find_borders(binary_image)
    x1, y1, line1, m_l, c_l = lin_reg(left)
    x2, y2, line2, m_r, c_r = lin_reg(right)


    # Plot the signal and the fitted line
    plt.figure(2)
    plt.plot(x1, y1, label='left signal')
    plt.plot(x1, line1, label='Fitted Line for left signal')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.plot(x2, y2, label='right signal')
    plt.plot(x2, line2, label='Fitted Line for right signal')
    plt.title('Signal with Fitted Line')
    plt.legend()
    plt.grid(True)
    plt.show()

    '''
    p1 = [c_l, 0]
    pt1 = (c_l, 0)
    p2 = [c_r, 0]
    pt2 = (c_r, 0)
    p3 = [m_r * (height-1) + c_r, height-1]
    pt3 = (m_r * (height-1) + c_r, height-1)
    p4 = [m_l * (height-1) + c_l, height-1]
    pt4 = (m_l * (height-1) + c_l, height-1)

    print(f'height is {height}, width is {width}')
    print(f'top left is {p1}, top right is {p2}')
    print(f'bottom left is {p4}, bottom right is {p3}')

    draw_bounding_box(image, [pt1, pt3])


    # Applying perspective projection
    source_points = np.array([p1, p2, p3, p4], dtype=np.float32)
    desti_points = np.array([p1, p2, [c_r, height-1], [c_l, height-1]], dtype=np.float32)
    # Compute the perspective transformation matrix
    tf_matrix = cv2.getPerspectiveTransform(source_points, desti_points)

    # Apply the perspective transformation
    tf_image = cv2.warpPerspective(binary_image, tf_matrix, (binary_image.shape[1], binary_image.shape[0]))
    transformed_image = cv2.bitwise_not(tf_image)
    plt.figure(3)
    plt.imshow(transformed_image)
    cv2.imwrite('transformed_image.png', transformed_image)


    plt.show()
    '''


'''
    repeating the same steps as above 
    
    left_tr, right_tr = find_borders(transformed_image)
    x1t, y1t, line1t, m_lt, c_lt = lin_reg(left_tr)
    x2t, y2t, line2t, m_rt, c_rt = lin_reg(right_tr)

    # Plot the transformed signal and the fitted line
    plt.figure(4)
    plt.plot(x1t, y1t, label='left transformed signal')
    # plt.plot(x1t, line1t, label='Fitted Line for left transformed signal')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.plot(x2t, y2t, label='right transformed signal')
    # plt.plot(x2t, line2t, label='Fitted Line for right transformed signal')
    plt.title('Transformed Signal with Fitted Line')
    plt.legend()
    plt.grid(True)
'''

    # plt.show()

if __name__ == "__main__":
    main()

