import cv2

image = cv2.imread("../images/label1.jpeg")

if image is None:
    print("Image not found")
else:
    print("Image loaded")
    resized = cv2.resize(image, (300, 300)) # cv2.resize(image, (width, height))
    cv2.imshow("Original Image", image)
    cv2.imshow("Resized Image", resized)

    cv2.imwrite("../output/resized_output.png", resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()