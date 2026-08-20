import cv2

image = cv2.imread("../images/label1.jpeg")

if image is None:
    print("Oops! Your is not working")
else:
    print("Image loaded successfully!")

    cv2.circle(image, (150, 150), 50, (0, 255,0), 0)

    cv2.imshow("Drawing Circle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()