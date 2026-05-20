import cv2
import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sg


def lin_reg(signal, fig_num):
    y = np.array(signal)
    x = np.arange(len(signal))

    coefficients = np.polyfit(x, y, 1)
    slope, intercept = coefficients
    # Fit line equation
    line = slope * x + intercept

    # Plot the signal and the fitted line
    plt.figure(fig_num)
    plt.plot(x, y, label='Signal_2')
    plt.plot(x, line, label='Fitted Line2')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Signal with Fitted Line')
    plt.legend()
    plt.grid(True)
    # plt.show()

    return slope, intercept


# Read the binary image
binary_image = cv2.imread('binary_image_test_large.png', cv2.IMREAD_GRAYSCALE)

# Ensure the image is binary (threshold if necessary)
_, binary_image = cv2.threshold(binary_image, 127, 255, cv2.THRESH_BINARY)

# Get the height and width of the image
height, width = binary_image.shape

# Initialize an array to store the width of foreground for each row
foreground_widths = []
left = []
right = []
fg_corners = []
# Iterate over each row
for row in range(height):
    # Get the row of the binary image
    row_data = binary_image[row, :]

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

print(f'foreground indices shape is {foreground_indices.shape}')
# Convert the list to a NumPy array
foreground_widths = np.array(foreground_widths)

max_val = max(foreground_widths)
max_row = np.argmax(foreground_widths)

min_val = min(foreground_widths)
min_row = np.argmin(foreground_widths)

print(f'max width is {max_val} and it is present in {max_row} row')
print(f'min width is {min_val} and it is present in {min_row} row')

# Draw a horizontal line at the specified row
cv2.line(binary_image, (0, max_row), (width - 1, max_row), (0, 255, 0), 15)
cv2.line(binary_image, (0, min_row), (width - 1, min_row), (0, 255, 0), 15)

# peaks, _ = find_peaks(foreground_widths)
# plt.plot(foreground_widths)

'''
# Plot lines connecting consecutive peak points
for i in range(len(peaks) - 1):
    plt.plot([peaks[i], peaks[i+1]], [foreground_widths[peaks[i]], foreground_widths[peaks[i+1]]], color='red')
'''

# plt.show()

plt.figure(1)
plt.plot(foreground_widths)
plt.ylim(0)


print(f'left values size is {len(left)} and first 5 values are {left[:5]}')

plt.figure(2)
plt.plot(left)
plt.plot(right)
plt.ylim(1600)

# Display the image with the line drawn
'''
name = 'Image with Horizontal Line'
cv2.namedWindow(name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(name, (500,600))
cv2.imshow(name, binary_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
'''

signal = foreground_widths
# Find local minima in the first 500 indices
first_minima_indices = sg.argrelextrema(signal[:500], np.less)[0]
first_minima_value = signal[first_minima_indices]

# Find local minima in the last 100 indices
last_minima_indices = sg.argrelextrema(signal[-500:], np.less)[0] + len(signal) - 500
last_minima_values = signal[last_minima_indices]

print(f'the minima indices at the start of signal are {first_minima_indices[1]}')
print(f'the minima indices at the end of signal are {last_minima_indices[-2]}')

m, c = lin_reg(signal, 6)
print(f"slope is {m} and intercept is {c}")

m_l, c_l = lin_reg(left, 7)
m_r, c_r = lin_reg(right, 7)

p1 = [0, c_l]
p2 = [0, c_r]
p3 = [4607, m_r*4607+c_r]
p4 = [4607, m_l*4607+c_l]

source_points = np.array([p1, p2, p3, p4], dtype=np.float32)
desti_points = np.array([p1, p2, [4607, c_r], [4607, c_l]], dtype=np.float32)
# Compute the perspective transformation matrix
tf_matrix = cv2.getPerspectiveTransform(source_points, desti_points)

# Apply the perspective transformation
transformed_image = cv2.warpPerspective(binary_image, tf_matrix, (binary_image.shape[1], binary_image.shape[0]))

# Display the original and transformed images
name = 'Transformed Image'
cv2.namedWindow(name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(name, (500, 600))
cv2.imshow(name, transformed_image)
cv2.waitKey(0)
cv2.destroyAllWindows()


def find_peaks(signal, m, c):
    y = np.array(signal)
    l = len(signal)
    x = np.arange(l)
    y_l = m*x+c
    peak = []
    peak_ind = []
    for i in range(l-1):
        if y[i] < y_l[i]:
            if y[i+1] > y_l[i+1]:
                peak.append(y[i])
                peak_ind.append(i)

    valley = []
    valley_ind = []
    for i in range(4607):
        if y[i] > y_l[i]:
            if y[i + 1] < y_l[i + 1]:
                valley.append(y[i])
                valley_ind.append(i)

    return peak, peak_ind, valley, valley_ind


peak, peak_ind, valley, valley_ind = find_peaks(signal, m, c)
# print(f"second peak is found at {peak_ind[1]} and its value is {peak[1]}")

print('peak indices are ', peak_ind)
print('peak values are ', peak)
print('valley indices are ', valley_ind)
print('valley values are ', valley)

plt.figure(5)
plt.plot(signal)
plt.plot(peak_ind, peak, 'o')

plt.figure(4)
plt.imshow(binary_image)
plt.show()
