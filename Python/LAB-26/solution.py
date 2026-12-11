import numpy as np

print("IMAGE DATA PROCESSING TOOL\n")

# 1. Original 4x4 Pixel Grid
img = np.arange(10, 170, 10).reshape(4, 4)
print("--- 1. Original 4x4 Pixel Grid ---")
print(img)
print("Shape      :", img.shape)
print("Dimensions :", img.ndim)

# 2. Pixel Indexing
print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel [0, 0] :", img[0, 0])
print("Bottom-right   [-1, -1]:", img[-1, -1])

row = int(input("Enter row index (0-3) to inspect    : "))
col = int(input("Enter column index (0-3) to inspect : "))
print(f"Pixel at ({row}, {col}) = {img[row, col]}")

# 3. Slicing & Cropping
print("\n--- 3. Slicing & Cropping ---")
col_idx = int(input("Enter column index (0-3) to extract full column: "))
print("Column 1 pixels:", img[:, col_idx])

crop = img[0:2, 0:2].copy()
print("\nCropped Top-Left 2x2 Region:")
print(crop)

brightness = int(input("\nEnter brightness value to add to cropped patch (e.g., 25): "))
brightened_crop = crop + brightness
print("Brightened Crop:")
print(brightened_crop)
print("Original Image Top-Left [0, 0] Still Unchanged:", img[0, 0])

# 4. Reshaping & Orientation
print("\n--- 4. Reshaping & Orientation ---")
reshaped_img = img.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped_img)

print("Transposed (.T):")
print(img.T)

flattened_img = img.flatten()
print("Flattened Back to 1D:", flattened_img)
print("Flattened Shape     :", flattened_img.shape)