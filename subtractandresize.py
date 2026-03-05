import cv2
import numpy as np

flame = cv2.imread("flame.png")
cityboi = cv2.imread("cityboi.png")

subtracted = cv2.subtract(flame, cityboi)
cv2.imshow("Subtracted Image", subtracted)
cv2.waitKey(0)
cv2.destroyAllWindows()

def resize_to_width(image, width):
    h, w = image.shape[:2]
    height = int(h * (width / w))
    return cv2.resize(image, (width, height))

resizedtoscaleflame = resize_to_width(flame, 400)
cv2.imshow("Resized Image", resizedtoscaleflame)
cv2.waitKey(0)
cv2.destroyAllWindows()