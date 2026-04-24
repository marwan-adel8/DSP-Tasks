from PIL import Image, ImageOps
import numpy as np

# 1. فتح الصورة باستخدام Pillow
img = Image.open('hero.png')

# 2. عرض بيانات الصورة (موجودة في السكشن)
print(f"Size: {img.size}")
print(f"Format: {img.format}")
print(f"Mode: {img.mode}")

# 3. تحويل الصورة لـ Numpy Array عشان نعالجها
img_array = np.array(img)

# 4. عكس الألوان (Inversion)
# لو الصورة ألوان (RGB) بنطرح كل بكسل من 255
inverted_array = 255 - img_array

# 5. تحويل الـ Array لـ صورة تاني وعرضها
inverted_img = Image.fromarray(inverted_array)
inverted_img.show()

# 6. حفظ الصورة الناتجة
inverted_img.save('hero_inverted.png')

# 7. (إضافي من السكشن) عكس قناة لونية واحدة فقط (مثلاً القناة الخضراء Green)
green_inverted = img_array.copy()
green_inverted[:, :, 1] = 255 - green_inverted[:, :, 1]
green_inverted_img = Image.fromarray(green_inverted)
green_inverted_img.show()