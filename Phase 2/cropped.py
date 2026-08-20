import cv2

image = cv2.imread("../images/label1.jpeg")

if image is not None:
    cropped = image[100:200, 50:150]
    cv2.imshow("Original", image)
    cv2.imshow("Cropped", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("")