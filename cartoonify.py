from src.image_processing import cartoonify
from src.utils import load_image, save_image


def main():

    input_path = "image/input.jpg"
    output_path = "image/cartoon_output.jpg"

    image = load_image(input_path)

    cartoon_image = cartoonify(image)

    save_image(output_path, cartoon_image)

    print("Cartoon image created successfully!")


if __name__ == "__main__":
    main()