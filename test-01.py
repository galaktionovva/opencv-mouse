import cv2
import numpy as np

# Mouse callback function
def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Left mouse button clicked at: ({x}, {y})")
        cv2.circle(img, (x, y), 5, (0, 0, 255), -1) # Draw a red circle
        cv2.imshow("Image", img)

# Create a black image
img = np.zeros((500, 500, 3), np.uint8)

# Create a window and set the mouse callback
cv2.namedWindow("Image")
cv2.setMouseCallback("Image", mouse_callback)

# Display the image and wait for a key press
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()