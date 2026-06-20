from PIL import Image

filename = 'brand-logo.png' 

try:
    # Open your original logo image
    img = Image.open(filename)

    # Define the sizes needed for modern web
    # sizes = [(16, 16), (32, 32), (180, 180), (192, 192), (512, 512)]
    # for fonts brand name, we can use smaller sizes
    sizes = [(16, 4), (32, 8), (48, 16), (180, 60), (192, 64), (512, 128)]

    # Generate and save the standard PNG icons
    for size in sizes:
        # LANCZOS provides the best quality for downscaling
        resized_img = img.resize(size, Image.Resampling.LANCZOS)
        resized_img.save(f'brand-favicon-{size[0]}x{size[1]}.png')

    # Generate the standard .ico file (contains multiple sizes internally)
    img.save('brand-logo-favicon.ico', format='ICO', sizes=[(16, 4), (32, 8), (48, 16), (180, 60), (192, 64), (512, 128)])

    # Generate the modern .ico file (contains multiple sizes internally)
    # img.save('brand-logo-favicon-modern.ico', format='ICO', sizes=[(16, 16), (32, 32), (180, 180), (192, 192), (512, 512)])

    print("Success! All favicons generated.")

except FileNotFoundError:
    print(f"Error: Could not find {filename}. Make sure the image is in the same folder.")