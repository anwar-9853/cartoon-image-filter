# 🎨 Cartoon Image Filter Using OpenCV

## Overview

This project implements a **cartoon image generation pipeline** using computer vision techniques with **OpenCV**. The system transforms a normal image into a cartoon-style image by combining **noise reduction, edge detection, and color smoothing techniques**.

The project demonstrates practical applications of image processing, including filtering, thresholding, and edge-preserving smoothing.

---

## 🚀 Features

- Load and process input images
- Convert images to grayscale
- Apply median filtering for noise reduction
- Perform adaptive threshold-based edge detection
- Apply bilateral filtering for color smoothing
- Generate cartoon-style images
- Save processed output images

---

## 🧠 Image Processing Pipeline

```
Input Image
     |
     ↓
Grayscale Conversion
     |
     ↓
Median Blur (Noise Reduction)
     |
     ↓
Adaptive Thresholding (Edge Detection)
     |
     ↓
Bilateral Filtering (Color Smoothing)
     |
     ↓
Cartoon Image Output
```

---

## 🛠️ Technologies Used

- Python 3.12.8
- OpenCV
- NumPy
- Matplotlib
- Jupyter Notebook

---

## 📂 Project Structure

```
cartoon-image-filter/
│
├── README.md
├── requirements.txt
├── .gitignore
├── cartoonify.py
│
├── image/
│   ├── input.jpg
│   └── cartoon_output.jpg
│
├── notebooks/
│   └── Cartoon_Filter.ipynb
│
└── src/
    ├── __init__.py
    ├── image_processing.py
    └── utils.py
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/anwar9853/cartoon-image-filter.git
```

### 2. Navigate into the project

```bash
cd cartoon-image-filter
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

---

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Place your image inside:

```
images/input.jpg
```

Run:

```bash
python cartoonify.py
```

The generated cartoon image will be saved as:

```
images/cartoon_output.jpg
```

---

## 📊 Results

The algorithm produces a cartoon-like image by:

- Detecting important edges in the image
- Removing unwanted noise
- Preserving important color information
- Combining edges with smoothed colors

Example output:

```
Input Image → Cartoon Image
```

---

## 🔬 Methods Explained

### Median Blur

Used to reduce noise while preserving important image structures.

### Adaptive Thresholding

Detects edges by calculating thresholds locally for different image regions.

### Bilateral Filtering

Smooths colors while preserving sharp edges, making the image look cartoon-like.

---

## 🔮 Future Improvements

- Add Sobel and Canny edge detection comparison
- Implement real-time webcam cartoon filtering
- Add Streamlit web interface
- Deploy as an online image processing application
- Improve cartoon effects using deep learning models

---

## 👨‍💻 Author

**Anwar Mohammed Beshir**

Computer Vision | Machine Learning | Artificial Intelligence

GitHub:
https://github.com/anwar-9853

---

## 📜 License

This project is licensed under the MIT License.
