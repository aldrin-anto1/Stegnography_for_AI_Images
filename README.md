# 🖼️ AI Image Steganography using Python

A production-grade Python project that hides secret messages inside images using **Least Significant Bit (LSB) Steganography**. This project demonstrates bit-level manipulation, image processing, and digital watermarking concepts used in AI image provenance, copyright protection, and hidden metadata storage.

---

## 📌 Project Overview

Steganography is the technique of concealing information inside another medium so that the existence of the information is hidden.

In this project:

- A secret text message is converted into binary.
- Each binary bit is embedded into the least significant bit of image pixels.
- The modified image appears visually identical to the original.
- The hidden message can later be extracted exactly.

This concept is highly relevant to AI-generated image watermarking and content authenticity.

---

## 🚀 Features

- Encode secret messages into images
- Decode hidden messages from images
- Supports PNG and other lossless formats
- Automatic message delimiter handling
- Capacity validation
- Command-line interface
- Robust error handling
