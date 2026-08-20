import cv2

image = cv2.imread("../images/label1.jpeg")

if image is None:
    print("Oops! Your is not working")
else:
    print("Image loaded successfully!")

    pt1 = (50, 50)
    pt2 = (250, 200)
    color = (0, 255, 0)
    thickness = 2

    cv2.rectangle(image, pt1, pt2, color, thickness)

    cv2.imshow("Drawing Rectangle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()