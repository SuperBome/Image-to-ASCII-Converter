from PIL import Image

# grayscale (70 chars), from densest to lightest (Last one is blank)
gscale1 = r"$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "

def brightness_to_char(brightness: int, gscale: str = gscale1) -> str:
    """
    Brightness map (0..255) on a char of gscale.
    - brightness=0 -> gscale[0]
    - brightness=255 -> gscale[-1]
    """
    n = len(gscale)
    idx = int((brightness / 255) * (n - 1))
    return gscale[idx]

image = Image.open("test.jpg").convert('RGB')

with open("myfile1.txt", "w", encoding="utf-8") as file:
    for j in range(image.height):
        for i in range(image.width):
            R, G, B = image.getpixel((i, j))
            brightness = int((R + G + B) / 3)
            ch = brightness_to_char(brightness)
            file.write(ch)
        file.write("\n")
