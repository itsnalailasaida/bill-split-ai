import streamlit as st
from PIL import Image
import easyocr
import numpy as np
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title("AI Bill Splitter")

uploaded_file = st.file_uploader(
    "Upload Receipt",
    type=["jpg", "png", "jpeg"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(image)

    image_np = np.array(image)

    reader = easyocr.Reader(['en'])

    result = reader.readtext(
        image_np,
        detail=0
    )

    st.subheader("Hasil OCR")

    for text in result:
        st.write(text)

    tesseract_result = pytesseract.image_to_string(image)

    st.subheader("Hasil Tesseract OCR")

    st.write(tesseract_result)

    participants = st.text_input(
        "Masukkan nama peserta (pisahkan dengan koma)"
    )

    if participants:

        names = participants.split(",")

        st.subheader("Daftar Peserta")

        for name in names:
            st.write(name)

        items = [
            {"item": "Burger", "price": 25000},
            {"item": "Tea", "price": 10000},
            {"item": "Fries", "price": 15000},
        ]

        st.subheader("Daftar Item")

        for item in items:

            st.write(
                item["item"],
                "- Rp",
                item["price"]
            )

        bill = {}

        for name in names:
            bill[name] = 0

        st.subheader("Pembagian Bill")

        for item in items:

            payer = st.selectbox(
                f"Siapa bayar {item['item']}?",
                names
            )

            bill[payer] += item["price"]

        st.subheader("Total Pembayaran")

        for person, total in bill.items():

            st.write(
                person,
                ": Rp",
                total
            )
