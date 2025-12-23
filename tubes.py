import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

image = None
hsv_image = None

# -----------------------------
# Load Image
# -----------------------------
def load_image():
    global image, hsv_image

    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
    )

    if not file_path:
        return

    image = cv2.imread(file_path)
    image = cv2.resize(image, (300, 300))
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    show_image(image, panel_original)

# -----------------------------
# Segmentasi HSV
# -----------------------------
def segment_image():
    if image is None:
        return

    lower = np.array([hmin.get(), smin.get(), vmin.get()])
    upper = np.array([hmax.get(), smax.get(), vmax.get()])

    mask = cv2.inRange(hsv_image, lower, upper)

    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    segmented = cv2.bitwise_and(image, image, mask=mask)

    show_image(mask, panel_mask, gray=True)
    show_image(segmented, panel_segmented)

# -----------------------------
# Show Image
# -----------------------------
def show_image(img, panel, gray=False):
    if gray:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    else:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    img = Image.fromarray(img)
    img = ImageTk.PhotoImage(img)

    panel.config(image=img)
    panel.image = img

# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()
root.title("Aplikasi Segmentasi Buah - PCD")
root.geometry("1200x500")

# Frame gambar (SEJAJAR)
frame_images = tk.Frame(root)
frame_images.pack(pady=10)

panel_original = tk.Label(frame_images, text="Citra Asli")
panel_original.grid(row=0, column=0, padx=10)

panel_mask = tk.Label(frame_images, text="Mask")
panel_mask.grid(row=0, column=1, padx=10)

panel_segmented = tk.Label(frame_images, text="Segmentasi")
panel_segmented.grid(row=0, column=2, padx=10)

# Frame kontrol
frame_ctrl = tk.Frame(root)
frame_ctrl.pack(pady=10)

tk.Button(frame_ctrl, text="Load Image", width=15, command=load_image).grid(row=0, column=0, padx=5)
tk.Button(frame_ctrl, text="Segmentasi", width=15, command=segment_image).grid(row=0, column=1, padx=5)

# Slider HSV
hmin = tk.Scale(frame_ctrl, from_=0, to=179, orient=tk.HORIZONTAL, label="H Min")
hmin.grid(row=1, column=0)

hmax = tk.Scale(frame_ctrl, from_=0, to=179, orient=tk.HORIZONTAL, label="H Max")
hmax.set(179)
hmax.grid(row=1, column=1)

smin = tk.Scale(frame_ctrl, from_=0, to=255, orient=tk.HORIZONTAL, label="S Min")
smin.grid(row=2, column=0)

smax = tk.Scale(frame_ctrl, from_=0, to=255, orient=tk.HORIZONTAL, label="S Max")
smax.set(255)
smax.grid(row=2, column=1)

vmin = tk.Scale(frame_ctrl, from_=0, to=255, orient=tk.HORIZONTAL, label="V Min")
vmin.grid(row=3, column=0)

vmax = tk.Scale(frame_ctrl, from_=0, to=255, orient=tk.HORIZONTAL, label="V Max")
vmax.set(255)
vmax.grid(row=3, column=1)

info_text = """
Referensi Rentang HSV Warna Buah:
Merah   : H 0-10 / 160-179 | S 100-255 | V 100-255
Kuning  : H 20-35                | S 100-255 | V 100-255
Hijau   : H 36-85                  | S 80-255   | V 80-255
Oranye  : H 10-25                | S 120-255 | V 120-255
Ungu    : H 125-160             | S 80-255   | V 80-255
Coklat  : H 10-25                 | S 80-200   | V 50-150

"""

label_info = tk.Label(
    frame_ctrl,
    text=info_text,
    justify="left",
    fg="blue"
)
label_info.grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()
