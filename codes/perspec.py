import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('test3.png')

#plt.imshow(image)
#plt.show()


# Define the source and destination points
source_points = np.array([[312, 90], [441, 88], [223, 478], [447, 498]], dtype=np.float32)
destination_points = np.array([[300, 100], [500, 100], [300, 480], [500, 480]], dtype=np.float32)


# Compute the perspective transformation matrix
transformation_matrix = cv2.getPerspectiveTransform(source_points, destination_points)

# Apply the perspective transformation
transformed_image = cv2.warpPerspective(image, transformation_matrix, (image.shape[1], image.shape[0]))

# Display the original and transformed images
cv2.imshow('Original Image', image)
cv2.imshow('Transformed Image', transformed_image)
cv2.waitKey(0)
cv2.destroyAllWindows()