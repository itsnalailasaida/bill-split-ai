# AI Bill Splitter

Aplikasi web pembagi tagihan menggunakan AI OCR berbasis Streamlit.

## Features
- Upload receipt image
- OCR text detection
- Bill splitting system
- Total payment calculation

## OCR Models
1. EasyOCR
2. Tesseract OCR

## OCR Comparison

| Aspect | EasyOCR | Tesseract |
|---|---|---|
| Accuracy | Better | Medium |
| Speed | Fast | Medium |
| Small Text | Better | Less accurate |

## Conclusion

EasyOCR memberikan hasil lebih baik dalam membaca receipt dibanding Tesseract OCR.

## Installation

```bash
pip install -r requirements.txt
```

## Run App

```bash
python -m streamlit run app.py
```

## Technologies
- Python
- Streamlit
- EasyOCR
- Tesseract OCR

## Weakness
- OCR kadang salah membaca receipt blur
- Parsing item belum otomatis

## Future Improvement
- Auto item detection
- Export PDF
- Better UI
