
<div align="center">

# PixelForge

### Image Processing Studio

A modern Python desktop application for interactive image editing,
processing, transformation, and visual analysis.

![Version](https://img.shields.io/badge/version-3.0.0-10B981?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image_Processing-10B981?style=for-the-badge)
![Tests](https://img.shields.io/badge/Local_Tests-61_Passed-10B981?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active_Development-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)

**Built with Python, CustomTkinter, and Pillow.**

</div>

---

## Overview

PixelForge is a desktop image processing studio designed to provide
an intuitive editing experience through a modern dark-themed interface.

The project explores graphical user interface development, digital
image processing, event-driven programming, software architecture,
automated testing, and continuous integration.

PixelForge evolved from a basic image processing application into
a feature-rich desktop editor with interactive editing tools and
a dedicated image processing engine.

## Features

### Image Editing

- Brightness adjustment
- Contrast adjustment
- Colour saturation adjustment
- Sharpness adjustment
- Real-time adjustment previews
- Grayscale conversion
- Colour inversion
- Sepia filter

### Image Effects

- Gaussian blur
- Sharpening
- Edge detection
- Emboss effect

### Image Transformations

- Clockwise and counterclockwise rotation
- Horizontal and vertical flipping
- Custom image resizing
- Aspect ratio locking
- Interactive mouse-based cropping

### Professional Workspace

- Modern dark interface with emerald accents
- Drag-and-drop image importing
- Zoom in and zoom out
- Fit-to-window preview
- Image panning
- Side-by-side original and edited comparison
- RGB histogram visualization
- Image information panel
- Undo and redo history
- Original image restoration
- Keyboard shortcuts

### Image Import and Export

- PNG
- JPEG
- WebP
- BMP
- TIFF import
- Adjustable export quality for supported formats
- Automatic EXIF orientation correction

## Screenshots

### Main Workspace

A modern dark-themed editing environment with emerald accents.

![PixelForge Workspace](screenshots/workspace.png)

### Before and After Comparison

Compare original and edited images side by side.

![Before and After Comparison](screenshots/comparison.png)

### Interactive Cropping

Select and crop specific image regions directly within the workspace.

![Interactive Cropping](screenshots/cropping.png)

### Advanced Image Adjustments

Fine-tune image properties with interactive controls and RGB histogram visualization.

![Advanced Image Adjustments](screenshots/adjustments.png)


## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| CustomTkinter | Modern graphical user interface |
| Tkinter | Desktop interface and event handling |
| Pillow | Image processing and manipulation |
| TkinterDnD2 | Drag-and-drop functionality |
| Pytest | Automated unit testing |
| Git | Version control |
| GitHub Actions | Continuous integration |

## Project Architecture

```text
PixelForge/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── tests/
│   └── test_image_engine.py
│
├── main.py
├── image_engine.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Application Layer

`main.py`

Responsible for:

- Graphical user interface
- User interactions and event handling
- Image previews
- Editing history
- Interactive cropping
- Zooming and panning
- Histogram visualization
- Import and export workflows

### Image Processing Layer

`image_engine.py`

Contains reusable image processing functions independent
of the graphical interface.

This separation allows the image processing operations
to be tested without launching the desktop application.

### Testing Layer

`tests/test_image_engine.py`

Contains automated tests covering image processing behaviour,
input validation, transformations, and image preservation.

## Installation

### Prerequisites

- Python 3.14 recommended
- Git
- A working Tkinter installation
- pip package manager

### 1. Obtain the Project

Clone the repository:

```bash
git clone https://github.com/satjeetyyc/PixelForge.git
cd PixelForge
```


### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch PixelForge

```bash
python main.py
```

If your system uses `python3` instead of `python`,
adjust the commands accordingly.

## Keyboard Shortcuts

| Action | macOS | Windows / Linux |
|---|---|---|
| Open image | Cmd + O | Ctrl + O |
| Export image | Cmd + S | Ctrl + S |
| Undo | Cmd + Z | Ctrl + Z |
| Redo | Cmd + Shift + Z | Ctrl + Shift + Z |

## Automated Testing

PixelForge includes 61 automated unit tests.

The test suite covers:

- Image loading and saving
- Colour filters
- Brightness, contrast, saturation, and sharpness
- Image rotation and flipping
- Resizing and cropping
- Invalid input handling
- Image effects
- Image information
- Original image preservation

Run the complete test suite:

```bash
python -m pytest -v
```

Run tests with compact output:

```bash
python -m pytest -q
```

### Latest Local Test Result

```text
61 passed in 0.03s
```

Test execution times may vary between systems.

## Continuous Integration

A GitHub Actions workflow is configured to automatically
install dependencies and execute the test suite across
multiple operating system and Python environments.

Remote workflow execution will be verified after
the repository is published.

The automated tests currently cover the image processing
engine rather than the complete graphical interface.

## Version History

| Version | Release | Highlights |
|---|---|---|
| v1.0 | Initial development | Core image processing engine |
| v2.0.0 | Advanced Editor | Desktop interface, filters, adjustments, editing history |
| v2.1.0 | Emerald Edition | Refined visual styling and emerald accents |
| v3.0.0 | Professional Studio | Interactive cropping, zoom, pan, histogram, comparison and drag-and-drop |

Automated testing and continuous integration were added
following the v3.0.0 milestone.

## Known Limitations

- Imported images are converted to RGB, so transparency
  is not currently preserved.
- Large images may require additional processing time.
- Editing history can consume significant memory for large images.
- Full graphical interface compatibility across operating
  systems has not yet been verified.

## Development Roadmap

- [x] Core image processing engine
- [x] Desktop graphical interface
- [x] Live image adjustments
- [x] Undo and redo system
- [x] Interactive cropping
- [x] Zoom and pan controls
- [x] Drag-and-drop importing
- [x] RGB histogram
- [x] Side-by-side comparison
- [x] Automated unit testing
- [x] Continuous integration configuration
- [ ] Cross-platform verification
- [ ] Large-image performance optimization
- [ ] Transparency preservation
- [ ] Batch image processing
- [ ] Custom filter presets
- [ ] Standalone application packaging
- [ ] Automated graphical interface testing

## Development and Learning

PixelForge is an independent educational portfolio project
developed with AI-assisted programming and documentation.

The project serves as a practical exploration of Python,
desktop software development, image processing, testing,
version control, and software engineering practices.

## Developer

**Satjeet Mahay**

Computer Science Student  
University of Calgary  
Calgary, Alberta, Canada

[GitHub Profile](https://github.com/satjeetyyc)

## License

PixelForge is distributed under the MIT License.

See the [LICENSE](LICENSE) file for details.

---

<div align="center">

**PixelForge — Image Processing Studio**

Built with Python. Designed for exploration.

</div>
