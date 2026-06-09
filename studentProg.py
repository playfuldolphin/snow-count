# Snow Count - Noah Wilson
# Asks the user for a PNG file and counts the number of nearly white pixels
# (pixels where red, green, and blue fractions are all above 0.75)

import matplotlib.pyplot as plt
import numpy as np

filename = input("Enter file name: ")
img = plt.imread(filename)

countSnow = 0
t = 0.75

for i in range(img.shape[0]):
    for j in range(img.shape[1]):
        if img[i,j,0] > t and img[i,j,1] > t and img[i,j,2] > t:
            countSnow = countSnow + 1

print("Number of white pixels:", countSnow)
