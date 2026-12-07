
"""
PixelForge - Image Processing Engine
Developer: Satjeet Mahay
Version: 1.0

Core image-processing operations powered by Pillow.
"""

from PIL import Image, ImageOps, ImageEnhance, ImageFilter


# ==========================================
# 01. IMAGE IMPORT AND EXPORT
# ==========================================

def load_image(file_path):
    """Load an image and correct its orientation."""
    with Image.open(file_path) as image:
        return ImageOps.exif_transpose(image).convert("RGB")


def save_image(image, file_path):
    """Save the processed image."""
    image.save(file_path)


# ==========================================
# 02. COLOUR FILTERS
# ==========================================

def grayscale(image):
    """Convert an image to grayscale."""
    return ImageOps.grayscale(image).convert("RGB")


def invert_colors(image):
    """Invert all image colours."""
    return ImageOps.invert(image.convert("RGB"))


def sepia(image):
    """Apply a vintage sepia filter."""
    gray = ImageOps.grayscale(image)

    return ImageOps.colorize(
        gray,
        black="#241508",
        white="#F5DEB3"
    )


# ==========================================
# 03. IMAGE ADJUSTMENTS
# ==========================================

def adjust_brightness(image, factor):
    """Adjust image brightness."""
    return ImageEnhance.Brightness(image).enhance(factor)


def adjust_contrast(image, factor):
    """Adjust image contrast."""
    return ImageEnhance.Contrast(image).enhance(factor)


def adjust_saturation(image, factor):
    """Adjust colour saturation."""
    return ImageEnhance.Color(image).enhance(factor)


def adjust_sharpness(image, factor):
    """Adjust image sharpness."""
    return ImageEnhance.Sharpness(image).enhance(factor)


# ==========================================
# 04. IMAGE TRANSFORMATIONS
# ==========================================

def flip_horizontal(image):
    """Mirror the image horizontally."""
    return ImageOps.mirror(image)


def flip_vertical(image):
    """Flip the image vertically."""
    return ImageOps.flip(image)


def rotate_left(image):
    """Rotate the image 90 degrees counterclockwise."""
    return image.transpose(Image.Transpose.ROTATE_90)


def rotate_right(image):
    """Rotate the image 90 degrees clockwise."""
    return image.transpose(Image.Transpose.ROTATE_270)


def resize_image(image, width, height):
    """Resize the image to specified dimensions."""
    if width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive.")

    return image.resize(
        (width, height),
        Image.Resampling.LANCZOS
    )


def crop_image(image, left, top, right, bottom):
    """Crop the image using specified coordinates."""
    if not (
        0 <= left < right <= image.width
        and 0 <= top < bottom <= image.height
    ):
        raise ValueError("Invalid crop coordinates.")

    return image.crop((left, top, right, bottom))


# ==========================================
# 05. IMAGE EFFECTS
# ==========================================

def blur_image(image, radius=2):
    """Apply a Gaussian blur."""
    return image.filter(
        ImageFilter.GaussianBlur(radius)
    )


def sharpen_image(image):
    """Apply a sharpening filter."""
    return image.filter(ImageFilter.SHARPEN)


def edge_detection(image):
    """Detect edges within the image."""
    return image.filter(ImageFilter.FIND_EDGES)


def emboss_image(image):
    """Apply an embossed effect."""
    return image.filter(ImageFilter.EMBOSS)


# ==========================================
# 06. IMAGE INFORMATION
# ==========================================

def get_image_info(image):
    """Return basic image information."""
    return {
        "width": image.width,
        "height": image.height,
        "mode": image.mode,
        "pixels": image.width * image.height
    }
