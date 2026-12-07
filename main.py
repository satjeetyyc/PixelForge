
"""
PixelForge - Image Processing Studio
Developer: Satjeet Mahay
Version: 2.0

Desktop image editor powered by CustomTkinter and Pillow.
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

import customtkinter as ctk
from PIL import Image

import image_engine as engine


# ==========================================
# 01. APPLICATION CONFIGURATION
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BACKGROUND = "#0D1117"
PANEL = "#161B22"
BUTTON = "#21262D"
HOVER = "#30363D"
ACCENT = "#38BDF8"
TEXT = "#F0F6FC"
MUTED = "#8B949E"
GREEN = "#10B981"
GREEN_DARK = "#047857"


# ==========================================
# 02. MAIN APPLICATION
# ==========================================

class PixelForge(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("PixelForge | Image Processing Studio")
        self.geometry("1250x850")
        self.minsize(1000, 700)
        self.configure(fg_color=BACKGROUND)

        self.original_image = None
        self.current_image = None
        self.preview_image = None
        self.display_image = None

        self.undo_stack = []
        self.redo_stack = []
        self.history_limit = 10

        self.file_name = ""
        self.show_original = False
        self.sliders = {}
        self.slider_labels = {}

        self.create_interface()
        self.bind_shortcuts()


    # ==========================================
    # 03. USER INTERFACE
    # ==========================================

    def create_interface(self):

        header = ctk.CTkFrame(
            self,
            fg_color=PANEL,
            corner_radius=0
        )
        header.pack(fill="x")

        ctk.CTkLabel(
            header,
            text="PixelForge",
            font=("Arial", 34, "bold"),
            text_color=ACCENT
        ).pack(pady=(15, 0))

        ctk.CTkLabel(
            header,
            text="I M A G E   P R O C E S S I N G   S T U D I O",
            font=("Arial", 11),
            text_color=MUTED
        ).pack(pady=(0, 15))

        workspace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        workspace.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=12
        )

        # Left toolbar

        sidebar = ctk.CTkScrollableFrame(
            workspace,
            width=190,
            fg_color=PANEL,
            corner_radius=10
        )
        sidebar.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )

        self.section(sidebar, "FILE")

        self.tool_button(
            sidebar, "Import Image",
            self.import_image, "#0369A1"
        )

        self.tool_button(
            sidebar, "Export Image",
            self.export_image, GREEN_DARK
        )

        self.section(sidebar, "HISTORY")

        self.tool_button(sidebar, "Undo", self.undo)
        self.tool_button(sidebar, "Redo", self.redo)
        self.tool_button(sidebar, "Reset Image", self.reset_image)

        self.section(sidebar, "COLOUR FILTERS")

        filters = [
            ("Grayscale", engine.grayscale),
            ("Invert Colours", engine.invert_colors),
            ("Sepia", engine.sepia),
        ]

        for name, operation in filters:
            self.tool_button(
                sidebar,
                name,
                lambda op=operation, n=name:
                    self.apply_operation(op, n)
            )

        self.section(sidebar, "EFFECTS")

        effects = [
            ("Gaussian Blur", engine.blur_image),
            ("Sharpen", engine.sharpen_image),
            ("Edge Detection", engine.edge_detection),
            ("Emboss", engine.emboss_image),
        ]

        for name, operation in effects:
            self.tool_button(
                sidebar,
                name,
                lambda op=operation, n=name:
                    self.apply_operation(op, n)
            )

        self.section(sidebar, "TRANSFORM")

        transformations = [
            ("Rotate Left", engine.rotate_left),
            ("Rotate Right", engine.rotate_right),
            ("Flip Horizontal", engine.flip_horizontal),
            ("Flip Vertical", engine.flip_vertical),
        ]

        for name, operation in transformations:
            self.tool_button(
                sidebar,
                name,
                lambda op=operation, n=name:
                    self.apply_operation(op, n)
            )

        self.tool_button(
            sidebar, "Resize Image", self.resize_dialog
        )

        self.tool_button(
            sidebar, "Crop Image", self.crop_dialog
        )

        # Central image preview

        center = ctk.CTkFrame(
            workspace,
            fg_color=PANEL,
            corner_radius=10
        )
        center.pack(
            side="left",
            fill="both",
            expand=True
        )

        preview_header = ctk.CTkFrame(
            center,
            fg_color="transparent"
        )
        preview_header.pack(fill="x", padx=15, pady=10)

        self.preview_title = ctk.CTkLabel(
            preview_header,
            text="IMAGE PREVIEW",
            font=("Arial", 13, "bold"),
            text_color=MUTED
        )
        self.preview_title.pack(side="left")

        self.compare_button = ctk.CTkButton(
            preview_header,
            text="View Original",
            width=125,
            fg_color=BUTTON,
            hover_color=HOVER,
            command=self.toggle_original
        )
        self.compare_button.pack(side="right")

        self.canvas = ctk.CTkFrame(
            center,
            fg_color=BACKGROUND,
            corner_radius=8
        )
        self.canvas.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=(0, 12)
        )

        self.image_label = ctk.CTkLabel(
            self.canvas,
            text="No image loaded\n\nImport an image to begin",
            font=("Arial", 18),
            text_color=MUTED
        )
        self.image_label.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        self.canvas.bind(
            "<Configure>",
            lambda event: self.update_preview()
        )

        # Right adjustment panel

        adjustments = ctk.CTkScrollableFrame(
            workspace,
            width=230,
            fg_color=PANEL,
            corner_radius=10
        )
        adjustments.pack(
            side="right",
            fill="y",
            padx=(10, 0)
        )

        self.section(adjustments, "ADJUSTMENTS")

        for name in [
            "Brightness",
            "Contrast",
            "Saturation",
            "Sharpness"
        ]:
            self.create_slider(adjustments, name)

        self.tool_button(
            adjustments,
            "Apply Adjustments",
            self.apply_adjustments,
            GREEN_DARK
        )

        self.tool_button(
            adjustments,
            "Reset Sliders",
            self.reset_sliders
        )

        self.section(adjustments, "IMAGE INFORMATION")

        self.info_label = ctk.CTkLabel(
            adjustments,
            text="No image loaded",
            justify="left",
            anchor="w",
            wraplength=210,
            font=("Arial", 12),
            text_color=MUTED
        )
        self.info_label.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.section(adjustments, "KEYBOARD SHORTCUTS")

        shortcuts = (
            "Cmd / Ctrl + O : Open\n"
            "Cmd / Ctrl + S : Export\n"
            "Cmd / Ctrl + Z : Undo\n"
            "Cmd / Ctrl + Shift + Z : Redo"
        )

        ctk.CTkLabel(
            adjustments,
            text=shortcuts,
            justify="left",
            font=("Arial", 11),
            text_color=MUTED
        ).pack(padx=8, pady=10)

        # Status bar

        self.status_label = ctk.CTkLabel(
            self,
            text="Ready | Import an image to begin",
            font=("Arial", 12),
            text_color=ACCENT
        )
        self.status_label.pack(pady=(0, 5))

        ctk.CTkLabel(
            self,
            text="Developed by Satjeet Mahay | PixelForge v2.0",
            font=("Arial", 11),
            text_color=MUTED
        ).pack(pady=(0, 10))


    # ==========================================
    # 04. INTERFACE COMPONENTS
    # ==========================================

    def section(self, parent, text):

        ctk.CTkLabel(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            text_color=ACCENT,
            anchor="w"
        ).pack(
            fill="x",
            padx=10,
            pady=(18, 6)
        )


    def tool_button(
        self, parent, text, command, colour=BUTTON
    ):

        button = ctk.CTkButton(
            parent,
            text=text,
            command=command,
            height=34,
            fg_color=colour,
            hover_color=GREEN if colour == GREEN_DARK else HOVER,
            corner_radius=6,
            font=("Arial", 12)
        )

        button.pack(
            fill="x",
            padx=5,
            pady=3
        )

        return button


    def create_slider(self, parent, name):

        row = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )
        row.pack(fill="x", padx=8, pady=(12, 0))

        ctk.CTkLabel(
            row,
            text=name,
            font=("Arial", 12),
            text_color=TEXT
        ).pack(side="left")

        value_label = ctk.CTkLabel(
            row,
            text="1.00",
            text_color=GREEN
        )
        value_label.pack(side="right")

        slider = ctk.CTkSlider(
            parent,
            from_=0,
            to=2,
            number_of_steps=100,
            progress_color=GREEN,
            button_color=GREEN,
            button_hover_color=GREEN_DARK,
            command=lambda value, n=name:
                self.slider_changed(n, value)
        )

        slider.set(1)
        slider.pack(fill="x", padx=8, pady=(5, 10))

        self.sliders[name] = slider
        self.slider_labels[name] = value_label


    # ==========================================
    # 05. IMAGE IMPORT AND EXPORT
    # ==========================================

    def import_image(self):

        path = filedialog.askopenfilename(
            title="Import Image",
            filetypes=[
                (
                    "Image Files",
                    "*.png *.jpg *.jpeg *.webp *.bmp *.tiff"
                ),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        try:
            image = engine.load_image(path)

            self.original_image = image.copy()
            self.current_image = image
            self.file_name = os.path.basename(path)

            self.undo_stack.clear()
            self.redo_stack.clear()

            self.show_original = False
            self.reset_sliders()
            self.refresh()

            self.set_status(
                f"Imported: {self.file_name}"
            )

        except Exception as error:
            messagebox.showerror(
                "Import Error",
                str(error)
            )


    def export_image(self):

        if not self.require_image():
            return

        path = filedialog.asksaveasfilename(
            title="Export Image",
            defaultextension=".png",
            initialfile="pixelforge_export.png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg"),
                ("WebP Image", "*.webp"),
                ("Bitmap Image", "*.bmp")
            ]
        )

        if not path:
            return

        try:
            image = (
                self.preview_image
                if self.preview_image is not None
                else self.current_image
            )

            engine.save_image(image, path)

            self.set_status(
                f"Exported: {os.path.basename(path)}"
            )

            messagebox.showinfo(
                "Export Successful",
                "Your image has been saved successfully."
            )

        except Exception as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )


    # ==========================================
    # 06. IMAGE PREVIEW
    # ==========================================

    def update_preview(self):

        if self.current_image is None:
            return

        if self.show_original:
            image = self.original_image
        elif self.preview_image is not None:
            image = self.preview_image
        else:
            image = self.current_image

        width = max(1, self.canvas.winfo_width() - 30)
        height = max(1, self.canvas.winfo_height() - 30)

        if width < 10 or height < 10:
            return

        preview = image.copy()

        preview.thumbnail(
            (width, height),
            Image.Resampling.LANCZOS
        )

        self.display_image = ctk.CTkImage(
            light_image=preview,
            dark_image=preview,
            size=preview.size
        )

        self.image_label.configure(
            image=self.display_image,
            text=""
        )


    def toggle_original(self):

        if not self.require_image():
            return

        self.show_original = not self.show_original

        if self.show_original:
            self.compare_button.configure(
                text="View Edited"
            )
            self.preview_title.configure(
                text="ORIGINAL IMAGE"
            )
        else:
            self.compare_button.configure(
                text="View Original"
            )
            self.preview_title.configure(
                text="EDITED IMAGE"
            )

        self.update_preview()


    # ==========================================
    # 07. IMAGE PROCESSING
    # ==========================================

    def apply_operation(self, operation, name):

        if not self.require_image():
            return

        try:
            source = (
                self.preview_image
                if self.preview_image is not None
                else self.current_image
            )

            result = operation(source)

            self.push_history()
            self.current_image = result

            self.reset_sliders()
            self.refresh()

            self.set_status(f"Applied: {name}")

        except Exception as error:
            messagebox.showerror(
                "Processing Error",
                str(error)
            )


    # ==========================================
    # 08. LIVE IMAGE ADJUSTMENTS
    # ==========================================

    def slider_changed(self, name, value):

        self.slider_labels[name].configure(
            text=f"{value:.2f}"
        )

        if self.current_image is None:
            return

        image = self.current_image.copy()

        operations = [
            ("Brightness", engine.adjust_brightness),
            ("Contrast", engine.adjust_contrast),
            ("Saturation", engine.adjust_saturation),
            ("Sharpness", engine.adjust_sharpness)
        ]

        for adjustment, operation in operations:

            factor = self.sliders[adjustment].get()

            if abs(factor - 1) > 0.001:
                image = operation(image, factor)

        self.preview_image = image
        self.show_original = False

        self.compare_button.configure(
            text="View Original"
        )

        self.preview_title.configure(
            text="ADJUSTMENT PREVIEW"
        )

        self.update_preview()
        self.set_status("Previewing adjustments")


    def apply_adjustments(self):

        if not self.require_image():
            return

        if self.preview_image is None:
            self.set_status("No adjustments to apply")
            return

        self.push_history()

        self.current_image = self.preview_image.copy()

        self.reset_sliders()
        self.refresh()

        self.set_status("Adjustments applied")


    def reset_sliders(self):

        for name, slider in self.sliders.items():
            slider.set(1)

            self.slider_labels[name].configure(
                text="1.00"
            )

        self.preview_image = None

        if self.current_image is not None:
            self.update_preview()


    # ==========================================
    # 09. UNDO AND REDO
    # ==========================================

    def push_history(self):

        if self.current_image is None:
            return

        self.undo_stack.append(
            self.current_image.copy()
        )

        if len(self.undo_stack) > self.history_limit:
            self.undo_stack.pop(0)

        self.redo_stack.clear()


    def undo(self):

        if not self.require_image():
            return

        if self.preview_image is not None:
            self.reset_sliders()
            self.refresh()
            self.set_status("Pending adjustments cancelled")
            return

        if not self.undo_stack:
            self.set_status("Nothing to undo")
            return

        self.redo_stack.append(
            self.current_image.copy()
        )

        self.current_image = self.undo_stack.pop()

        self.reset_sliders()
        self.refresh()

        self.set_status("Undo successful")


    def redo(self):

        if not self.require_image():
            return

        if not self.redo_stack:
            self.set_status("Nothing to redo")
            return

        self.undo_stack.append(
            self.current_image.copy()
        )

        self.current_image = self.redo_stack.pop()

        self.reset_sliders()
        self.refresh()

        self.set_status("Redo successful")


    def reset_image(self):

        if not self.require_image():
            return

        self.push_history()

        self.current_image = self.original_image.copy()

        self.reset_sliders()
        self.refresh()

        self.set_status("Original image restored")


    # ==========================================
    # 10. RESIZING AND CROPPING
    # ==========================================

    def resize_dialog(self):

        if not self.require_image():
            return

        width = simpledialog.askinteger(
            "Resize Image",
            "Enter new width in pixels:",
            initialvalue=self.current_image.width,
            minvalue=1,
            maxvalue=10000,
            parent=self
        )

        if width is None:
            return

        height = simpledialog.askinteger(
            "Resize Image",
            "Enter new height in pixels:",
            initialvalue=self.current_image.height,
            minvalue=1,
            maxvalue=10000,
            parent=self
        )

        if height is None:
            return

        self.apply_operation(
            lambda image: engine.resize_image(
                image, width, height
            ),
            f"Resize to {width} x {height}"
        )


    def crop_dialog(self):

        if not self.require_image():
            return

        width = self.current_image.width
        height = self.current_image.height

        coordinates = simpledialog.askstring(
            "Crop Image",
            "Enter left, top, right, bottom coordinates:",
            initialvalue=f"0, 0, {width}, {height}",
            parent=self
        )

        if coordinates is None:
            return

        try:
            values = [
                int(value.strip())
                for value in coordinates.split(",")
            ]

            if len(values) != 4:
                raise ValueError(
                    "Enter exactly four coordinates."
                )

            self.apply_operation(
                lambda image: engine.crop_image(
                    image, *values
                ),
                "Crop Image"
            )

        except ValueError as error:
            messagebox.showerror(
                "Invalid Coordinates",
                str(error)
            )


    # ==========================================
    # 11. APPLICATION UTILITIES
    # ==========================================

    def require_image(self):

        if self.current_image is None:

            messagebox.showwarning(
                "No Image",
                "Please import an image first."
            )

            return False

        return True


    def update_image_info(self):

        if self.current_image is None:
            return

        info = engine.get_image_info(
            self.current_image
        )

        self.info_label.configure(
            text=(
                f"File: {self.file_name}\n\n"
                f"Width: {info['width']} px\n"
                f"Height: {info['height']} px\n"
                f"Colour Mode: {info['mode']}\n"
                f"Pixels: {info['pixels']:,}\n\n"
                f"Undo History: {len(self.undo_stack)}\n"
                f"Redo History: {len(self.redo_stack)}"
            )
        )


    def refresh(self):

        self.show_original = False

        self.compare_button.configure(
            text="View Original"
        )

        self.preview_title.configure(
            text="EDITED IMAGE"
        )

        self.update_preview()
        self.update_image_info()


    def set_status(self, message):

        self.status_label.configure(
            text=message,
        text_color=GREEN
        )


    def bind_shortcuts(self):

        shortcuts = {
            "o": self.import_image,
            "s": self.export_image,
            "z": self.undo,
            "Shift-z": self.redo
        }

        modifiers = ["Control"]

        if self.tk.call("tk", "windowingsystem") == "aqua":
            modifiers.append("Command")

        for modifier in modifiers:
            for key, action in shortcuts.items():

                self.bind(
                    f"<{modifier}-{key}>",
                    lambda event, fn=action: fn()
                )


# ==========================================
# 12. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    app = PixelForge()
    app.mainloop()
