import cv2

image = cv2.imread("../images/celebrities.jpg")

if image is not None:
    success = cv2.imwrite("../output/output_celebrities.jpg", image)
    if success:
        print("Image saved successfully as output_celebrities.jpg")
    else:
        print("Failed to save an image")
else:
    print("Could not load the image")