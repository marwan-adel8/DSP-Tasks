import cv2

# 1. قراءة الصورة الأصلية
img = cv2.imread('hero.png') 

# 2. تحويل الصورة لرمادي (Grayscale)
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. حفظ الصورة الرمادي في ملف جديد
cv2.imwrite('hero_gray.png', gray_img)

# 4. عرض الصورة الأصلية والرمادي
cv2.imshow('Original Image', img)
cv2.imshow('Gray Image', gray_img)

# 5. تثبيت النوافذ
cv2.waitKey(0) 
cv2.destroyAllWindows()