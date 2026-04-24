import cv2
import numpy as np
import random

# 1. قراءة الصورة وتحويلها لرمادي (لأن النويز بيضاف للرمادي في السكشن)
img = cv2.imread('hero.png', cv2.IMREAD_GRAYSCALE)

# 2. إضافة Salt and Pepper Noise (يدوياً كما في السكشن)
noise_img = img.copy()
rows, cols = noise_img.shape
number_of_pixels = random.randint(300, 10000) # تحديد عدد النقاط العشوائية

for i in range(number_of_pixels):
    y_coord = random.randint(0, rows - 1)
    x_coord = random.randint(0, cols - 1)
    # إضافة "ملح" (نقطة بيضاء)
    noise_img[y_coord, x_coord] = 255

for i in range(number_of_pixels):
    y_coord = random.randint(0, rows - 1)
    x_coord = random.randint(0, cols - 1)
    # إضافة "فلفل" (نقطة سوداء)
    noise_img[y_coord, x_coord] = 0

# 3. إزالة الضوضاء باستخدام Median Filter (الحل الموجود في السكشن)
# رقم 5 هو حجم الـ Window (Kernel Size)
denoised_img = cv2.medianBlur(noise_img, 5)

# 4. عرض النتائج
cv2.imshow('Noisy Image', noise_img)
cv2.imshow('Denoised (Clean) Image', denoised_img)

cv2.waitKey(0)
cv2.destroyAllWindows()