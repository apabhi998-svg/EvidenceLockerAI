import cv2
import numpy as np

def detect_fake(image_path):

    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    variance = np.var(gray)

    if variance < 500:
        return "Fake"
    else:
        return "Real"
    