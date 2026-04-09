import os

file_path = "/Users/koray/Desktop/islamiowebapp/script.js"
with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

replacements = {
    'meta_title: "Islamio | Prayer times, Qibla, dhikr and daily inspiration",': 'store_availability: "Live on App Store, coming soon to Google Play!",\n      meta_title: "Islamio | Prayer times, Qibla, dhikr and daily inspiration",',
    'meta_title: "Islamio | Namaz Vakitleri, Kıble, Zikir ve Günlük İlham",': 'store_availability: "App Store\'da yayında, Google Play\'e çok yakında!",\n      meta_title: "Islamio | Namaz Vakitleri, Kıble, Zikir ve Günlük İlham",',
    'meta_title: "Islamio | مواقيت الصلاة، القبلة، الذكر والإلهام اليومي",': 'store_availability: "متاح في App Store، وقريباً في Google Play!",\n      meta_title: "Islamio | مواقيت الصلاة، القبلة، الذكر والإلهام اليومي",',
    'meta_title: "Islamio | Gebetszeiten, Qibla, Dhikr und tägliche Inspiration",': 'store_availability: "Live im App Store, bald bei Google Play!",\n      meta_title: "Islamio | Gebetszeiten, Qibla, Dhikr und tägliche Inspiration",',
    'meta_title: "Islamio | Horaires de prière, Qibla, dhikr et inspiration",': 'store_availability: "Disponible sur l\'App Store, bientôt sur Google Play !",\n      meta_title: "Islamio | Horaires de prière, Qibla, dhikr et inspiration",',
    'meta_title: "Islamio | নামাজের সময়, কিবলা, জিকির এবং প্রতিদিনের অনুপ্রেরণা",': 'store_availability: "অ্যাপ স্টোরে উপলব্ধ, গুগল প্লে-তে খুব শিগগিরই আসছে!",\n    meta_title: "Islamio | নামাজের সময়, কিবলা, জিকির এবং প্রতিদিনের অনুপ্রেরণা",',
    'meta_title: "Islamio | Waktu Salat, Kiblat, Zikir, dan Inspirasi Harian",': 'store_availability: "Tersedia di App Store, segera hadir di Google Play!",\n    meta_title: "Islamio | Waktu Salat, Kiblat, Zikir, dan Inspirasi Harian",',
    'meta_title: "Islamio | نماز کے اوقات، قبلہ، ذکر اور روزمرہ کی ترغیب",': 'store_availability: "App Store پر دستیاب، Google Play پر جلد آرہا ہے!",\n    meta_title: "Islamio | نماز کے اوقات، قبلہ، ذکر اور روزمرہ کی ترغیب",',
    'meta_title: "Islamio | Waktu Solat, Kiblat, Zikir dan Inspirasi Harian",': 'store_availability: "Tersedia di App Store, akan datang ke Google Play!",\n    meta_title: "Islamio | Waktu Solat, Kiblat, Zikir dan Inspirasi Harian",'
}

for old, new in replacements.items():
    if old in text:
        text = text.replace(old, new)
    else:
        print(f"Warning: Not found: {old}")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(text)

print("Added store_availability to all languages!")
