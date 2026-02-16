# Python-ning yengil versiyasi
FROM python:3.11-slim

# Tizim paketlarini yangilash va kerakli kutubxonalarni o'rnatish
# pdf2image uchun poppler-utils, pytesseract uchun tesseract-ocr kerak
RUN apt-get update && apt-get install -y \
    poppler-utils \
    tesseract-ocr \
    libtesseract-dev \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Ishchi katalogni belgilash
WORKDIR /app

# Kutubxonalar ro'yxatini nusxalash va o'rnatish
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Loyiha fayllarini nusxalash
COPY . .

# Botni ishga tushirish
CMD ["python", "main.py"]