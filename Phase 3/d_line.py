import cv2

image = cv2.imread("../images/label1.jpeg")

if image is None:
    print("Oops! Your is not working")
else:
    print("Image loaded successfully!")

    pt1 = (50, 100)
    pt2 = (300, 100)
    color = (0, 255, 0)
    thickness = 1

    cv2.line(image, pt1, pt2, color, thickness)

    cv2.imshow("Drawing Line", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()