import cv2
import matplotlib.pyplot as plt
import math
import numpy as np
import random

def display_img(img_arr):
    # ADD vmin and vmax
    """
    Takes a numpy array and displays the image

    Arguements:
        img_arr : numpy array for the image
    """
    plt.imshow(img_arr, cmap="gray")
    plt.show()

def linear_filter(img_arr, kernel):
    # img_arr = img_arr.astype(np.float32)
    
    # return cv2.filter2D(img_arr, -1, kernel / np.sum(kernel))
    return cv2.blur(img_arr, (3, 3))

def produce_2d_ellipse(img_arr, dimensions, bit_depth, x_orgin, y_orgin, x_radius, y_radius):
    """
    Takes dimensions and bit depth and produces a random image with a white ellipse on a black background
    
    Arguements:
        length : int length of the image
        width : int width of the image
        bit_depth : int bit depth of the image
    """
    depth = 2**bit_depth - 1
    trans_x = random.randint(-2, 2)
    trans_y = random.randint(-2, 2)
    new_x_orgin = x_orgin + trans_x
    new_y_orgin = y_orgin + trans_y
    # if x_orgin < 1:
    #     x_orgin = 1
    # if x_orgin > dimensions - 2:
    #     x_orgin = dimensions - 2
    # if y_orgin < 1:
    #     y_orgin = 1
    # if y_orgin > dimensions - 2:
    #     y_orgin = dimensions - 2

    size_x = random.uniform(0, 0.05)
    size_y = random.uniform(0, 0.05)
    if random.randint(0, 1) == 0:
        new_x_radius = round(x_radius * (1 + size_x))
    else:
        new_x_radius = round(x_radius * (1 - size_x))
    if random.randint(0, 1) == 0:
        new_y_radius = round(y_radius * (1 + size_y))
    else:
        new_y_radius = round(y_radius * (1 - size_y))
    
    
    x_diff = new_x_orgin - new_x_radius
    x_sum = new_x_orgin + new_x_radius
    if x_diff > 0 and x_sum < dimensions - 1:
        x_radius = new_x_radius
        x_orgin = new_x_orgin + trans_x
        
    y_diff = new_y_orgin - new_y_radius
    y_sum = new_y_orgin + new_y_radius
    if y_diff > 0 and y_sum < dimensions - 1:
        y_radius = new_y_radius
        y_orgin = new_y_orgin + trans_y
    
    for i in range(dimensions):
        for e in range(dimensions):
            if in_ellipse(e, i, x_orgin, y_orgin, x_radius, y_radius):
                img_arr[i][e] = depth
    return x_orgin, y_orgin, x_radius, y_radius

def in_ellipse(x, y, x_orgin, y_orgin, x_radius, y_radius):
    """
    Checks if a point is in the ellipse
    """
    # function used to graph an ellipse
    # if the equation is less than or equal to 1 it's in the ellipse
    # orgins translate function to desired location
    return ((x - x_orgin)**2 / x_radius**2) + ((y - y_orgin)**2 / y_radius**2) <= 1

# Q1
def produce_3d_image(bit_depth = 8, dimensions = 244):

    vol = np.zeros((dimensions, dimensions, dimensions), dtype=np.float32)

    x_orgin = random.randint(1, dimensions - 1)
    y_orgin = random.randint(1, dimensions - 1)
    # random radius that fits in the image
    if x_orgin < dimensions // 2:
        x_radius = random.randint(1, x_orgin)
    else:
        x_radius = random.randint(1, dimensions - x_orgin)
    if y_orgin < dimensions // 2:
        y_radius = random.randint(1, y_orgin)
    else:
        y_radius = random.randint(1, dimensions - y_orgin)

    for frame in vol:
        x_orgin, y_orgin, x_radius, y_radius = produce_2d_ellipse(frame, dimensions, bit_depth, x_orgin, y_orgin, x_radius, y_radius)
    return vol

# CODE TO TEST Q1
# np.save('simulatedVessel.npy', produce_3d_image())
arr = np.load("simulatedVessel.npy")


# Apply Kernel
smooth_kernel = np.array([
    [1, 1, 1],
    [1, 2, 1],
    [1, 1, 1]
])


for _ in range(100):
    filtered_vol = arr.copy()
    for i in range(244):
        filtered_vol[i, :, :] = linear_filter(arr[i, :, :], smooth_kernel)
        filtered_vol[:, i, :] = linear_filter(arr[:, i, :], smooth_kernel)
        filtered_vol[:, :, i] = linear_filter(arr[:, :, i], smooth_kernel)
    arr = filtered_vol 

# arr = arr.astype(np.int8)
np.save('smoothSimulatedVessel.npy', arr)



# arr = np.load("simulatedVessel.npy")
# arr = arr.astype(np.int8)
# np.save('simulatedVessel.npy', arr)

arr = np.load("simulatedVessel.npy")
smoothed_arr = np.load("smoothSimulatedVessel.npy")

for slice_index in range(0, 244, 60):
    display_img(arr[slice_index])
    display_img(smoothed_arr[slice_index])
    display_img(arr[:, slice_index, :])
    display_img(smoothed_arr[:, slice_index, :])
    display_img(arr[:, :, slice_index])
    display_img(smoothed_arr[:, :, slice_index])



# for slice_index in range(0, 244, 60):
#     display_img(smoothed_arr[slice_index])
#     display_img(smoothed_arr[:, slice_index, :])
#     display_img(smoothed_arr[:, :, slice_index])



