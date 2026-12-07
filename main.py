"""
PixelForge - Image Processing Studio
Developer: Satjeet Mahay
Version: 3.0

Desktop image editor powered by CustomTkinter and Pillow.
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

import customtkinter as ctk
from PIL import Image, ImageTk
import math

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

        self.zoom = 1.0
        self.pan = [0, 0]
        self.compare = False
        self.crop_mode = False
        self.drag_start = None
        self.image_bounds = None
        self.photos = []
        self.create_interface()
        self.setup_drop()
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

        tools = ctk.CTkFrame(center, fg_color="transparent")
        tools.pack(fill="x", padx=8, pady=4)
        for label, action in [("−", lambda: self.change_zoom(1/1.25)),
                              ("+", lambda: self.change_zoom(1.25)),
                              ("Fit", self.fit_view), ("Compare", self.compare_view),
                              ("Crop", self.crop_dialog)]:
            ctk.CTkButton(tools, text=label, width=55, fg_color=BUTTON,
                          command=action).pack(side="left", padx=2)
        self.canvas = tk.Canvas(center, bg=BACKGROUND, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=12, pady=12)
        self.canvas.bind("<Configure>", lambda e: self.update_preview())
        self.canvas.bind("<ButtonPress-1>", self.pointer_down)
        self.canvas.bind("<B1-Motion>", self.pointer_move)
        self.canvas.bind("<ButtonRelease-1>", self.pointer_up)
        self.bind("<Escape>", lambda e: self.cancel_crop())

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

        self.section(adjustments, "RGB HISTOGRAM")
        self.histogram = tk.Canvas(adjustments, width=210, height=100,
                                   bg=BACKGROUND, highlightthickness=0)
        self.histogram.pack(fill="x", padx=5, pady=5)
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
            text="Developed by Satjeet Mahay | PixelForge v3.0",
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
            pady=(12, 4)
        )


    def tool_button(
        self, parent, text, command, colour=BUTTON
    ):

        button = ctk.CTkButton(
            parent,
            text=text,
            command=command,
            height=30,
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

    def import_image(self, path=None):

        path = path or filedialog.askopenfilename(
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

            self.zoom = 1.0
            self.pan = [0, 0]
            self.compare = False
            self.crop_mode = False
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

            options = {}
            if os.path.splitext(path)[1].lower() in (".jpg", ".jpeg", ".webp"):
                quality = simpledialog.askinteger("Export quality", "Quality (1–100):",
                    initialvalue=95, minvalue=1, maxvalue=100, parent=self)
                if quality is None:
                    return
                options["quality"] = quality
            image.save(path, **options)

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

    def edited_image(self):
        return self.preview_image if self.preview_image is not None else self.current_image

    def setup_drop(self):
        try:
            from tkinterdnd2 import TkinterDnD, DND_FILES
            TkinterDnD._require(self)
            self.canvas.drop_target_register(DND_FILES)
            self.canvas.dnd_bind("<<Drop>>", self.drop_image)
        except Exception:
            self.set_status("Drag and drop unavailable; use Import Image")

    def drop_image(self, event):
        paths = self.tk.splitlist(event.data)
        if paths:
            self.import_image(paths[0])
        return "copy"

    def update_preview(self):
        c = self.canvas
        w, h = c.winfo_width(), c.winfo_height()
        c.delete("all")
        self.photos = []
        self.image_bounds = None
        if self.current_image is None:
            c.create_text(w/2, h/2, text="Import or drop an image to begin", fill=MUTED)
            return
        if w < 20 or h < 40:
            return
        edited = self.edited_image()
        def draw(image, left, width, title, zoom, pan):
            scale = min(max(1,width-20)/image.width, max(1,h-45)/image.height)*zoom
            scale = min(scale, 4096/max(image.size))
            dw, dh = max(1,round(image.width*scale)), max(1,round(image.height*scale))
            x, y = left+(width-dw)/2+pan[0], (h-dh)/2+pan[1]+10
            photo = ImageTk.PhotoImage(image.resize((dw,dh), Image.Resampling.LANCZOS))
            self.photos.append(photo)
            c.create_image(x,y,anchor="nw",image=photo)
            c.create_text(left+width/2,12,text=title,fill=TEXT)
            return x,y,dw,dh
        if self.compare:
            draw(self.original_image,0,w/2,"ORIGINAL",1,(0,0))
            draw(edited,w/2,w/2,"EDITED",1,(0,0))
            c.create_line(w/2,0,w/2,h,fill=MUTED)
        else:
            image = self.original_image if self.show_original else edited
            self.image_bounds = draw(image,0,w,"ORIGINAL" if self.show_original else "EDITED",self.zoom,self.pan)
        self.draw_histogram(edited)

    def draw_histogram(self, image):
        if not hasattr(self, "histogram"):
            return
        c = self.histogram
        c.delete("all")
        sample = image.copy()
        sample.thumbnail((512,512))
        values = sample.convert("RGB").histogram()
        peak = max(1,max(values))
        for channel, color in enumerate(("#F87171","#34D399","#60A5FA")):
            points = []
            for i in range(256):
                points.extend((i*209/255, 98-96*values[channel*256+i]/peak))
            c.create_line(*points,fill=color)

    def change_zoom(self, factor):
        if self.current_image is None or self.compare:
            return
        self.cancel_crop()
        self.zoom = max(0.25,min(8,self.zoom*factor))
        self.update_preview()
        self.set_status(f"Zoom: {self.zoom*100:.0f}% of fit")

    def fit_view(self):
        self.zoom, self.pan = 1.0, [0,0]
        self.cancel_crop()
        self.update_preview()

    def compare_view(self):
        if self.require_image():
            self.cancel_crop()
            self.compare = not self.compare
            self.update_preview()

    def cancel_crop(self):
        self.crop_mode = False
        self.drag_start = None
        self.canvas.delete("selection")
        self.canvas.configure(cursor="")

    def pointer_down(self, event):
        if self.current_image is not None and not self.compare:
            self.drag_start = (event.x,event.y)

    def pointer_move(self, event):
        if self.drag_start is None:
            return
        x,y = self.drag_start
        if self.crop_mode:
            self.canvas.delete("selection")
            self.canvas.create_rectangle(x,y,event.x,event.y,outline=GREEN,width=2,tags="selection")
        else:
            self.pan[0] += event.x-x
            self.pan[1] += event.y-y
            self.drag_start = (event.x,event.y)
            self.update_preview()

    def pointer_up(self, event):
        start = self.drag_start
        self.drag_start = None
        if not self.crop_mode or start is None or self.image_bounds is None:
            return
        x,y,dw,dh = self.image_bounds
        image = self.edited_image()
        def convert(px,py):
            return (max(0,min(image.width,(px-x)*image.width/dw)),
                    max(0,min(image.height,(py-y)*image.height/dh)))
        a,b = convert(*start),convert(event.x,event.y)
        box = (math.floor(min(a[0],b[0])),math.floor(min(a[1],b[1])),
               math.ceil(max(a[0],b[0])),math.ceil(max(a[1],b[1])))
        self.cancel_crop()
        if box[2]<=box[0] or box[3]<=box[1]:
            return
        if messagebox.askyesno("Crop",f"Crop to {box[2]-box[0]} × {box[3]-box[1]} pixels?",parent=self):
            self.apply_operation(lambda im: engine.crop_image(im,*box),"Crop Image")
            self.fit_view()

    def toggle_original(self):

        if not self.require_image():
            return

        self.cancel_crop()
        self.compare = False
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

        if messagebox.askyesno("Aspect ratio", "Keep original aspect ratio?", parent=self):
            height = max(1, round(width * self.current_image.height / self.current_image.width))
            if height > 10000:
                messagebox.showerror("Resize", "Height exceeds 10000 pixels")
                return
        else:
            height = simpledialog.askinteger("Resize Image", "New height in pixels:",
                initialvalue=self.current_image.height, minvalue=1, maxvalue=10000, parent=self)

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
        self.compare = False
        self.show_original = False
        self.compare_button.configure(text="View Original")
        self.fit_view()
        self.crop_mode = True
        self.canvas.configure(cursor="crosshair")
        self.set_status("Drag a crop rectangle; Escape cancels")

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
        self.cancel_crop()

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
            "Shift-z": self.redo,
            "Shift-Z": self.redo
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
