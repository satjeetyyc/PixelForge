
"""
PixelForge - Automated Image Engine Tests
Developer: Satjeet Mahay

Unit tests for image processing operations,
file handling, transformations and validation.
"""

import pytest
from PIL import Image, UnidentifiedImageError
import image_engine as engine


# ==========================================
# 01. TEST FIXTURES
# ==========================================

@pytest.fixture
def sample_image():
    """Create a predictable test image."""
    return Image.new("RGB", (100, 80), (100, 150, 200))


@pytest.fixture
def patterned_image():
    """Create an asymmetric image for transformations."""
    image = Image.new("RGB", (3, 2))

    image.putdata([
        (255, 0, 0),
        (0, 255, 0),
        (0, 0, 255),
        (255, 255, 0),
        (255, 0, 255),
        (0, 255, 255)
    ])

    return image


# ==========================================
# 02. IMAGE IMPORT AND EXPORT
# ==========================================

def test_load_image(tmp_path, sample_image):
    path = tmp_path / "test.png"
    sample_image.save(path)

    result = engine.load_image(path)

    assert result.size == (100, 80)
    assert result.mode == "RGB"
    assert result.tobytes() == sample_image.tobytes()


def test_save_image(tmp_path, sample_image):
    path = tmp_path / "export.png"

    engine.save_image(sample_image, path)

    assert path.exists()

    with Image.open(path) as result:
        assert result.size == sample_image.size
        assert result.tobytes() == sample_image.tobytes()


def test_load_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        engine.load_image(tmp_path / "missing.png")


def test_load_invalid_file(tmp_path):
    path = tmp_path / "invalid.png"
    path.write_text("Not an image")

    with pytest.raises(UnidentifiedImageError):
        engine.load_image(path)


def test_load_rgba_image(tmp_path):
    path = tmp_path / "transparent.png"

    image = Image.new("RGBA", (20, 20), (100, 150, 200, 128))
    image.save(path)

    result = engine.load_image(path)

    assert result.mode == "RGB"
    assert result.size == (20, 20)


# ==========================================
# 03. COLOUR FILTERS
# ==========================================

def test_grayscale(sample_image):
    result = engine.grayscale(sample_image)

    red, green, blue = result.getpixel((0, 0))

    assert red == green == blue
    assert result.mode == "RGB"
    assert result.size == sample_image.size


def test_invert_colors(sample_image):
    result = engine.invert_colors(sample_image)

    assert result.getpixel((0, 0)) == (155, 105, 55)


def test_double_inversion(patterned_image):
    result = engine.invert_colors(
        engine.invert_colors(patterned_image)
    )

    assert result.tobytes() == patterned_image.tobytes()


def test_sepia(sample_image):
    result = engine.sepia(sample_image)

    red, green, blue = result.getpixel((0, 0))

    assert red > green > blue
    assert result.size == sample_image.size
    assert result.mode == "RGB"


# ==========================================
# 04. IMAGE ADJUSTMENTS
# ==========================================

def test_increase_brightness(sample_image):
    result = engine.adjust_brightness(sample_image, 1.5)

    assert result.getpixel((0, 0)) == (150, 225, 255)


def test_decrease_brightness(sample_image):
    result = engine.adjust_brightness(sample_image, 0.5)

    assert result.getpixel((0, 0)) == (50, 75, 100)


def test_zero_brightness(sample_image):
    result = engine.adjust_brightness(sample_image, 0)

    assert result.getpixel((0, 0)) == (0, 0, 0)


def test_contrast(patterned_image):
    result = engine.adjust_contrast(patterned_image, 0)

    assert len(set(result.get_flattened_data())) == 1


def test_saturation(sample_image):
    result = engine.adjust_saturation(sample_image, 0)

    red, green, blue = result.getpixel((0, 0))

    assert red == green == blue


def test_sharpness():
    image = Image.new("RGB", (9, 9), "black")
    image.putpixel((4, 4), (100, 100, 100))

    result = engine.adjust_sharpness(image, 2)

    assert result.getpixel((4, 4))[0] > 100
    assert result.size == image.size


@pytest.mark.parametrize("operation", [
    engine.adjust_brightness,
    engine.adjust_contrast,
    engine.adjust_saturation,
    engine.adjust_sharpness
])
def test_neutral_adjustments(patterned_image, operation):
    result = operation(patterned_image, 1.0)

    assert result.tobytes() == patterned_image.tobytes()


# ==========================================
# 05. IMAGE TRANSFORMATIONS
# ==========================================

def test_flip_horizontal(patterned_image):
    result = engine.flip_horizontal(patterned_image)

    assert result.getpixel((0, 0)) == (0, 0, 255)
    assert result.size == patterned_image.size


def test_flip_vertical(patterned_image):
    result = engine.flip_vertical(patterned_image)

    assert result.getpixel((0, 0)) == (255, 255, 0)
    assert result.size == patterned_image.size


def test_rotate_left(patterned_image):
    result = engine.rotate_left(patterned_image)

    assert result.size == (2, 3)
    assert result.getpixel((0, 0)) == (0, 0, 255)


def test_rotate_right(patterned_image):
    result = engine.rotate_right(patterned_image)

    assert result.size == (2, 3)
    assert result.getpixel((0, 0)) == (255, 255, 0)


def test_full_rotation(patterned_image):
    result = patterned_image

    for _ in range(4):
        result = engine.rotate_right(result)

    assert result.tobytes() == patterned_image.tobytes()


def test_resize(sample_image):
    result = engine.resize_image(sample_image, 200, 160)

    assert result.size == (200, 160)
    assert result.getpixel((0, 0)) == (100, 150, 200)


def test_crop(sample_image):
    result = engine.crop_image(
        sample_image, 10, 10, 60, 50
    )

    assert result.size == (50, 40)


def test_crop_pixel_accuracy(patterned_image):
    result = engine.crop_image(
        patterned_image, 1, 0, 3, 2
    )

    assert result.size == (2, 2)
    assert result.getpixel((0, 0)) == (0, 255, 0)


# ==========================================
# 06. INPUT VALIDATION
# ==========================================

@pytest.mark.parametrize("width,height", [
    (0, 100),
    (100, 0),
    (-50, 100),
    (100, -50)
])
def test_invalid_resize(sample_image, width, height):
    with pytest.raises(ValueError):
        engine.resize_image(sample_image, width, height)


@pytest.mark.parametrize("coordinates", [
    (-1, 0, 50, 50),
    (0, -1, 50, 50),
    (0, 0, 101, 50),
    (0, 0, 50, 81),
    (50, 50, 10, 10),
    (10, 10, 10, 50),
    (10, 10, 50, 10)
])
def test_invalid_crop(sample_image, coordinates):
    with pytest.raises(ValueError):
        engine.crop_image(sample_image, *coordinates)


# ==========================================
# 07. IMAGE EFFECTS
# ==========================================

@pytest.mark.parametrize("operation", [
    engine.blur_image,
    engine.sharpen_image,
    engine.edge_detection,
    engine.emboss_image
])
def test_effect_dimensions(sample_image, operation):
    result = operation(sample_image)

    assert result.size == sample_image.size
    assert result.mode == "RGB"


def test_gaussian_blur():
    image = Image.new("RGB", (21, 21), "black")
    image.putpixel((10, 10), (255, 255, 255))

    result = engine.blur_image(image, radius=2)

    assert result.getpixel((10, 10))[0] < 255
    assert result.getpixel((10, 9))[0] > 0


# ==========================================
# 08. IMAGE INFORMATION
# ==========================================

def test_image_information(sample_image):
    info = engine.get_image_info(sample_image)

    assert info["width"] == 100
    assert info["height"] == 80
    assert info["mode"] == "RGB"
    assert info["pixels"] == 8000


# ==========================================
# 09. ORIGINAL IMAGE PRESERVATION
# ==========================================

@pytest.mark.parametrize("operation", [
    engine.grayscale,
    engine.invert_colors,
    engine.sepia,
    engine.flip_horizontal,
    engine.flip_vertical,
    engine.rotate_left,
    engine.rotate_right,
    engine.blur_image,
    engine.sharpen_image,
    engine.edge_detection,
    engine.emboss_image,
    lambda image: engine.adjust_brightness(image, 1.5),
    lambda image: engine.adjust_contrast(image, 1.5),
    lambda image: engine.adjust_saturation(image, 1.5),
    lambda image: engine.adjust_sharpness(image, 1.5),
    lambda image: engine.resize_image(image, 6, 4),
    lambda image: engine.crop_image(image, 0, 0, 2, 2)
])
def test_original_preservation(patterned_image, operation):
    original_pixels = patterned_image.tobytes()
    original_size = patterned_image.size
    original_mode = patterned_image.mode

    operation(patterned_image)

    assert patterned_image.tobytes() == original_pixels
    assert patterned_image.size == original_size
    assert patterned_image.mode == original_mode
