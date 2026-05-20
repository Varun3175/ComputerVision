# prompt: A cylindrical object is present in an image. The axis of the cylinder should be calculated from the image

import cv2
import numpy as np


def find_cylinder_axis(image):
  """
  Finds the axis of a cylindrical object in an image.

  Args:
    image: The image.

  Returns:
    The axis of the cylindrical object in the image.
  """

  # Convert the image to grayscale.
  gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

  # Threshold the image to get a binary image.
  _, binary_image = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)

  # Apply PCA to find the orientation of the foreground.
  orientation = apply_pca(binary_image)

  # Calculate the axis of the cylinder.
  axis = np.cross(orientation, np.array([0, 0, 1]))

  # Normalize the axis.
  axis = axis / np.linalg.norm(axis)

  # Return the axis.
  return axis

def apply_pca(binary_image):
  """
  Applies PCA to find the orientation of foreground in a binary image.

  Args:
    binary_image: The binary image.

  Returns:
    The orientation of the foreground in the image.
  """

  # Find the contours in the image.
  contours, _ = cv2.findContours(binary_image, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

  # Find the largest contour.
  largest_contour = max(contours, key=cv2.contourArea)

  # Calculate the moments of the largest contour.
  moments = cv2.moments(largest_contour)

  # Calculate the covariance matrix of the moments.
  covariance_matrix = np.zeros((2, 2))
  covariance_matrix[0, 0] = moments['mu20']
  covariance_matrix[0, 1] = moments['mu11']
  covariance_matrix[1, 0] = moments['mu11']
  covariance_matrix[1, 1] = moments['mu02']

  # Calculate the eigenvectors and eigenvalues of the covariance matrix.
  eigenvalues, eigenvectors = np.linalg.eig(covariance_matrix)

  # The eigenvector with the largest eigenvalue corresponds to the orientation of the foreground.
  orientation = eigenvectors[:, np.argmax(eigenvalues)]

  # Return the orientation.
  return orientation



# Read the image.
image = cv2.imread('large_image.jpg')
img = cv2.resize(image,(900,600))

# Find the axis of the cylindrical object.
axis = find_cylinder_axis(image)

# Print the axis.
print(f'Axis of the cylindrical object: {axis}')

