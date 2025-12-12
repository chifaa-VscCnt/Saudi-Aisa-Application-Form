from PIL import Image

# Load the image
image = Image.open("tr_logo2.png")

# Convert to RGBA (if not already in that mode)
image = image.convert("RGBA")

# Create a new image with transparent background
new_image = Image.new("RGBA", image.size)

# Set a color that you want to treat as transparent
transparent_color = (255, 255, 255, 255)  # White color (change as needed)

# Loop through the pixels and replace the background color with transparent
for x in range(image.width):
    for y in range(image.height):
        current_color = image.getpixel((x, y))
        if current_color == transparent_color:  # If the color matches, make it transparent
            new_image.putpixel((x, y), (255, 255, 255, 0))  # Set transparent
        else:
            new_image.putpixel((x, y), current_color)

# Save the new image
new_image.save("logo_tra2.png")
