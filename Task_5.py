import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

# 1. تحميل ملف الصوت (تأكد إن عندك ملف اسمه audio.wav في نفس الفولدر)
# y هو مصفوفة البيانات، و sr هو الـ Sample Rate
y, sr = librosa.load('shata.wav')

# 2. طباعة بيانات الملف
print(f"Sample Rate: {sr}")
print(f"Audio Data Shape: {y.shape}")
print(f"Duration: {librosa.get_duration(y=y, sr=sr)} seconds")

# 3. رسم شكل الموجة (Waveform) - ده جزء مهم جداً في السكشن
plt.figure(figsize=(10, 4))
librosa.display.waveshow(y, sr=sr)
plt.title('Audio Waveform')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.show()