import cv2

img = cv2.imread('hero.png')

# 1. تغيير الحجم (Resizing) - مثلاً نخليها 300x300
resized_img = cv2.resize(img, (300, 300))

# 2. قص جزء من الصورة (Cropping) 
# ملحوظة: الأرقام دي افتراضية، تأكد إنها جوه أبعاد صورتك
cropped_img = img[50:200, 100:300]

# 3. الدوران (Rotation) - 90 درجة
rotated_img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# 4. قلب الصورة (Flipping) - أفقي
flipped_img = cv2.flip(img, 1)

# عرض النتائج (ممكن تفتحهم كلهم أو تختار اللي يعجبك)
cv2.imshow('Resized', resized_img)
cv2.imshow('Cropped', cropped_img)
cv2.imshow('Rotated', rotated_img)
cv2.imshow('Flipped', flipped_img)

cv2.waitKey(0)
cv2.destroyAllWindows()