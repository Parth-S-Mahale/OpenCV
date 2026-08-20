import cv2

image = cv2.imread("../images/label1.jpeg")

if image is None:
    print("Oops! Your is not working")
else:
    print("Image loaded successfully!")
    cv2.putText(image, "Hello Python Programmers", (50, 300), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 1)

    cv2.imshow("Adding text over image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()