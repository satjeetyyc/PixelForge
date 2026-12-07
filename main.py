
import customtkinter as ctk
from tkinter import filedialog, messagebox
from image_engine import (
    load_image,
    grayscale,
    invert_colors,
    adjust_brightness,
    adjust_contrast,
    save_image
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("PixelForge | Image Processing Studio")
app.geometry("1200x800")
app.minsize(900, 600)
app.configure(fg_color="#0D1117")

original_image = None
edited_image = None


# Image preview
def update_preview():
    if edited_image is None:
        return

    preview = edited_image.copy()
    preview.thumbnail((750, 500))

    display_image = ctk.CTkImage(
        light_image=preview,
        dark_image=preview,
        size=preview.size
    )

    image_label.configure(image=display_image, text="")
    image_label.image = display_image


# Import image
def open_image():
    global original_image, edited_image

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp *.webp")
        ]
    )

    if file_path:
        try:
            original_image = load_image(file_path)
            edited_image = original_image.copy()
            update_preview()
            status.configure(text="Image imported successfully")
        except Exception as error:
            messagebox.showerror("Import error", str(error))


# Apply grayscale
def apply_grayscale():
    global edited_image

    if edited_image is not None:
        edited_image = grayscale(edited_image)
        update_preview()
        status.configure(text="Grayscale applied")


# Invert colours
def apply_invert():
    global edited_image

    if edited_image is not None:
        edited_image = invert_colors(edited_image)
        update_preview()
        status.configure(text="Colours inverted")


# Reset image
def reset_image():
    global edited_image

    if original_image is not None:
        edited_image = original_image.copy()
        update_preview()
        status.configure(text="Image reset")


# Export image
def export_image():
    if edited_image is None:
        messagebox.showwarning("PixelForge", "Import an image first.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[
            ("PNG", "*.png"),
            ("JPEG", "*.jpg")
        ]
    )

    if file_path:
        try:
            save_image(edited_image, file_path)
            status.configure(text="Image exported successfully")
        except Exception as error:
            messagebox.showerror("Export error", str(error))


# Header
header = ctk.CTkFrame(app, fg_color="transparent")
header.pack(fill="x", padx=25, pady=20)

ctk.CTkLabel(
    header,
    text="PixelForge",
    font=("Arial", 38, "bold"),
    text_color="#38BDF8"
).pack()

ctk.CTkLabel(
    header,
    text="I M A G E   P R O C E S S I N G   S T U D I O",
    font=("Arial", 12),
    text_color="#94A3B8"
).pack()


# Main workspace
workspace = ctk.CTkFrame(app, fg_color="transparent")
workspace.pack(fill="both", expand=True, padx=25, pady=10)


# Sidebar
sidebar = ctk.CTkFrame(
    workspace,
    width=220,
    fg_color="#161B22",
    corner_radius=15
)
sidebar.pack(side="left", fill="y", padx=(0, 15))
sidebar.pack_propagate(False)

ctk.CTkLabel(
    sidebar,
    text="EDITING TOOLS",
    font=("Arial", 15, "bold"),
    text_color="#94A3B8"
).pack(pady=25)


def create_button(text, command, color="#21262D"):
    button = ctk.CTkButton(
        sidebar,
        text=text,
        command=command,
        height=45,
        corner_radius=8,
        fg_color=color,
        hover_color="#334155",
        font=("Arial", 14, "bold")
    )
    button.pack(fill="x", padx=15, pady=7)


create_button("Import Image", open_image, "#0369A1")
create_button("Grayscale", apply_grayscale)
create_button("Invert Colours", apply_invert)
create_button("Reset Image", reset_image)
create_button("Export Image", export_image, "#15803D")


# Image preview area
preview_frame = ctk.CTkFrame(
    workspace,
    fg_color="#161B22",
    corner_radius=15
)
preview_frame.pack(side="right", fill="both", expand=True)

image_label = ctk.CTkLabel(
    preview_frame,
    text="Your canvas awaits.\n\nImport an image to get started.",
    font=("Arial", 22, "bold"),
    text_color="#94A3B8"
)
image_label.pack(expand=True)


# Status bar
status = ctk.CTkLabel(
    app,
    text="Ready",
    font=("Arial", 12),
    text_color="#38BDF8"
)
status.pack(pady=5)

ctk.CTkLabel(
    app,
    text="Developed by Satjeet Mahay | PixelForge v1.0",
    font=("Arial", 12),
    text_color="#64748B"
).pack(pady=(0, 15))

app.mainloop()
