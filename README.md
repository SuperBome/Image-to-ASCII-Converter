# Image-to-ASCII-Converter
A simple Python script that converts an image into ASCII art using a grayscale character map.

## Overview

This script takes an image file as input, reads each pixel, calculates its brightness, and maps it to a corresponding ASCII character.  
The result is written to a text file that visually represents the image using ASCII characters.

## Features

- Converts any image into ASCII art  
- Uses a 70-character grayscale for smooth brightness transitions  
- Output is fully text-based and saved to a `.txt` file  

## Requirements

Make sure you have **Python 3** installed along with the **Pillow** library.

Install Pillow with:
```bash
pip install pillow
```

## Usage

1. Place the image you want to convert in the same folder as the script.  
2. Open the script and change the input and output filenames:
   ```python
   image = Image.open("your_image.jpg").convert('RGB')
   with open("output.txt", "w", encoding="utf-8") as file:
       ...
   ```
3. Run the script:
   ```bash
   python3 ascii_converter.py
   ```
4. The ASCII art will be saved in the output text file you specified.

## Notes

- You can adjust the character set in `gscale1` to change the visual style.  
- For better results, use smaller images or resize them before converting.  
- Each character roughly represents one pixel, so large images will produce large text files.  

## Example

Input:  
`test.jpg`

Output:  
`myfile1.txt`
