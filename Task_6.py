import speech_recognition as sr
import librosa
import numpy as np

# 1. تعريف ملف الصوت (تأكد إنه PCM WAV وموجود في نفس الفولدر)
audio_file = 'shata.wav'

# 2. تحميل الصوت باستخدام librosa (جزء سكشن 8 و 9 التمهيدي)
y, sr_rate = librosa.load(audio_file)
print(f"Sample Rate: {sr_rate}")

# 3. إنشاء كائن الـ Recognizer (بدء شغل سكشن 9)
recognizer = sr.Recognizer()

# 4. استخدام AudioFile لقراءة البيانات من الملف
with sr.AudioFile(audio_file) as source:
    # التقاط بيانات الصوت
    audio_data = recognizer.record(source)
    
    try:
        # تحويل الكلام إلى نص باستخدام Google API باللغة العربية
        # ملاحظة: show_all=False هو الوضع الافتراضي لطباعة النص مباشرة
        text = recognizer.recognize_google(audio_data, language='ar-EG')
        
        print("--- النص المستخرج من الصوت ---")
        print(text)
        
    except sr.UnknownValueError:
        print("جوجل لم تستطع فهم الكلام في الملف")
    except sr.RequestError as e:
        print(f"فشل الاتصال بخدمة جوجل؛ {e}")
    except Exception as ex:
        print(f"حدث خطأ غير متوقع: {ex}")