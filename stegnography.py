from PIL import Image

def text_to_binary(text: str) -> str:
    """
    Convert text into a binary string.
    Example:
        'A' -> '01000001'
    """
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary_data: str) -> str:
    """
    Convert binary string back to normal text.
    """
    chars = []

    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i + 8]

        if len(byte) < 8:
            break

        chars.append(chr(int(byte, 2)))
    print("converted to binary")

    return ''.join(chars)


def encode_image(input_image_path: str,
                 output_image_path: str,
                 secret_message: str) -> None:
    """
    Hide a secret message inside an image using LSB steganography.
    """

    image = Image.open(input_image_path).convert("RGB")

    pixels = list(image.getdata())

    delimiter = "####END####"
    secret_message += delimiter

    binary_message = text_to_binary(secret_message)

    max_capacity = len(pixels) * 3

    if len(binary_message) > max_capacity:
        raise ValueError("Message is too large for this image.")

    binary_index = 0
    new_pixels = []

    for pixel in pixels:
        r, g, b = pixel
        channels = [r, g, b]

        for i in range(3):
            if binary_index < len(binary_message):
                bit = int(binary_message[binary_index])

                channels[i] = (channels[i] & ~1) | bit

                binary_index += 1

        new_pixels.append(tuple(channels))

    encoded_image = Image.new(image.mode, image.size)
    encoded_image.putdata(new_pixels)

    encoded_image.save(output_image_path)

    print(f"Message successfully encoded into '{output_image_path}'")

def decode_image(encoded_image_path: str) -> str:
    """
    Extract the hidden message from an image.
    """

    image = Image.open(encoded_image_path).convert("RGB")
    pixels = list(image.getdata())

    binary_data = ""

    for pixel in pixels:
        for channel in pixel:
            binary_data += str(channel & 1)

    decoded_text = ""
    delimiter = "####END####"

    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i + 8]

        if len(byte) < 8:
            break

        decoded_text += chr(int(byte, 2))

        if delimiter in decoded_text:
            return decoded_text.replace(delimiter, "")

    return decoded_text

def main():
    """
    Command-line menu to encode or decode messages.
    """
    print("=" * 60)
    print("🖼️  Image Steganography Tool (LSB Method)")
    print("=" * 60)
    print("1. Encode a message into an image")
    print("2. Decode a message from an image")
    print("3. Exit")
    print("=" * 60)

    choice = input("Enter your choice (1/2/3): ").strip()

    if choice == "1":
        input_image = input("Enter input image path (e.g., input.png): ").strip()
        output_image = input("Enter output image path (e.g., encoded.png): ").strip()
        secret_message = input("Enter secret message: ").strip()

        try:
            encode_image(input_image, output_image, secret_message)
        except Exception as e:
            print(f"Error during encoding: {e}")

    elif choice == "2":
        encoded_image = input("Enter encoded image path: ").strip()

        try:
            message = decode_image(encoded_image)
            print("Decoded Message:")
            print("-" * 60)
            print(message)
            print("-" * 60)
        except Exception as e:
            print(f"Error during decoding: {e}")

    elif choice == "3":
        print("Exiting program.")

    else:
        print("Invalid choice. Please run the program again.")


if __name__ == "__main__":
    main()