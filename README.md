
<div align="center">

# PixelForge

### Image Processing Studio

A modern Python desktop application for interactive image editing,
processing, transformation, and visual analysis.

![Version](https://img.shields.io/badge/version-3.0.1-10B981?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.13%20%7C%203.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image_Processing-10B981?style=for-the-badge)
![Unit Tests](https://img.shields.io/badge/Unit_Tests-61-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)

[![PixelForge CI](https://github.com/satjeetyyc/PixelForge/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/satjeetyyc/PixelForge/actions/workflows/tests.yml)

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
├── screenshots/
│   ├── workspace.png
│   ├── comparison.png
│   ├── cropping.png
│   └── adjustments.png
│
├── tests/
│   └── test_image_engine.py
│
├── main.py
├── image_engine.py
├── requirements.txt
├── README.md
├── LICENSE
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

### Continuous Integration Layer

`.github/workflows/tests.yml`

Automatically installs dependencies and executes the
image processing test suite across multiple operating
systems and Python versions.

## Installation

### Prerequisites

- Python 3.14 recommended
- Git
- A working Tkinter installation
- pip package manager

The image processing test suite has been verified using
Python 3.13 and Python 3.14.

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

PixelForge includes 61 automated unit tests designed to
verify the behaviour and reliability of its image processing engine.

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

### Verified Local Test Result

```text
61 passed
```

Test execution times may vary between systems.

The automated tests currently focus on the image processing
engine rather than the complete graphical interface.

## Continuous Integration

PixelForge uses GitHub Actions to automatically install
dependencies and execute the automated test suite.

The workflow is triggered by:

- Pushes to the main branch
- Pull requests targeting the main branch
- Manual workflow execution

### Verified CI Environments

| Operating System | Python 3.13 | Python 3.14 |
|---|---|---|
| Ubuntu Linux | Passed | Passed |
| macOS | Passed | Passed |
| Windows | Passed | Passed |

All six configured CI jobs completed successfully in
the verified workflow run.

The workflow dependencies were subsequently updated to
resolve Node.js deprecation warnings.

[View verified CI run](https://github.com/satjeetyyc/PixelForge/actions/runs/47940238590)

[View latest workflow results](https://github.com/satjeetyyc/PixelForge/actions)

Cross-platform verification applies to the automated
image processing tests. Full graphical interface
compatibility remains a future testing objective.

## Version History

| Version | Milestone | Highlights |
|---|---|---|
| v1.0 | Initial development | Core image processing engine |
| v2.0.0 | Advanced Editor | Desktop interface, filters, adjustments, editing history |
| v2.1.0 | Emerald Edition | Refined visual styling and emerald accents |
| v3.0.0 | Professional Studio | Interactive cropping, zoom, pan, histogram, comparison and drag-and-drop |
| v3.0.1 | Portfolio Release | 61 automated unit tests, verified cross-platform CI, expanded documentation, screenshots and MIT license |

Automated testing, continuous integration, licensing,
and expanded documentation were added following
the v3.0.0 milestone.

## Known Limitations

- Imported images are converted to RGB, so transparency
  is not currently preserved.
- Large images may require additional processing time.
- Editing history can consume significant memory for large images.
- Full graphical interface compatibility across operating
  systems has not yet been verified.
- Automated tests currently focus on the image processing
  engine rather than graphical interface interactions.

## Development Roadmap

### Completed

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
- [x] Cross-platform image processing test verification
- [x] CI dependency modernization
- [x] Public repository documentation
- [x] MIT licensing

### Future Development

- [ ] Full cross-platform graphical interface verification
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
