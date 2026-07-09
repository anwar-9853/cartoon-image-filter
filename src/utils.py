import cv2


def load_image(image_path):
    """
    Load image from path.

    Args:
        image_path (str): Path to image.

    Returns:
        numpy.ndarray: Loaded image.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(
            f"Cannot load image: {image_path}"
        )

    return image


def save_image(output_path, image):
    """
    Save image.

    Args:
        output_path (str): Output file path.
        image (numpy.ndarray): Image to save.
    """

    cv2.imwrite(output_path, image)