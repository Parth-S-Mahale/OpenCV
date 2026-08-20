import cv2

image = cv2.imread("../images/celebrities.jpg")

if image is not None:
    height, width, dim = image.shape
    print(f"Image Loaded:\nHeight: {height}\nWidth: {width}\nChannels: {dim}")
else:
    print("could not load the image")