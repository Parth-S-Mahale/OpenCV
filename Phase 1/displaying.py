import cv2

image = cv2.imread("../images/celebrities.jpg")

if image is not None:
    cv2.imshow("Image showing", image) # open the window
    cv2.waitKey(0) # wait for a keyboard interrupt
    cv2.destroyAllWindows() # close the window
else:
    print("Could not load the image")