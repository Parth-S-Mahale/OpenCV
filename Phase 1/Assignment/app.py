from tkinter import filedialog
import cv2

# 1. Open the file explorer dialog
image_path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
)

# 2. Use the selected image
image = cv2.imread(image_path)

# 3. Load the image
if image is not None:
    cv2.imshow("Original Image:", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 4. Convert the image
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 5. Open the image
    cv2.imshow("Grayscale Image:", gray_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 6. Save the image
    save_path = filedialog.asksaveasfilename(
        title="Save This File",
        defaultextension=".jpg",
        filetypes=[("JPEG Image", "*.jpg"), ("PNG Image", "*.png")]
    )
    if save_path:
        success = cv2.imwrite(save_path, gray_image)
        if success:
            print(f"Image saved successfully as {save_path}")
        else:
            raise Exception("Could not save the image")
    else:
        raise Exception("Enter a valid image path")
else:
    raise Exception("Could not load the image")