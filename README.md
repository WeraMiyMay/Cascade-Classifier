<div align="center">

# 👁️‍🗨️ Real-Time Face Detection & Background Blur  
### *OpenCV project for detecting faces and blurring the background in live video*

</div>

---

## 📌 Overview

This project demonstrates a **real-time computer vision system** using **OpenCV** that:

- Detects human faces using **Haar Cascade Classifiers**
- Keeps the detected faces **sharp and clear**
- Applies **Gaussian blur** to the background
- Works **live from a webcam**

This effect is similar to the “Portrait Mode” blur found in many modern cameras and video call applications.

---

## 🎯 Project Purpose

The goal of this project is to explore:

### ✓ Classical face detection methods  
The code uses **Haar Cascades**, one of the earliest and most efficient algorithms for detecting frontal faces in real time.

### ✓ Real-time image processing  
Working with webcam input requires efficient frame-by-frame processing.

### ✓ Background segmentation  
Instead of complex neural networks, this project uses a simple **contour mask** to isolate the face region and blur everything else.

This makes the project lightweight and suitable even for low-performance hardware.

---

## 🛠️ Technologies Used

- **Python 3**
- **OpenCV (cv2)**  
- **NumPy**

---

## 🚀 How It Works

1. The webcam captures video frames.
2. Each frame is converted to grayscale for fast detection.
3. Haar Cascade detects face coordinates.
4. The system:
   - Extracts the face region  
   - Blurs the **entire frame**  
   - Merges the original face region with the blurred background  
5. The result is displayed in real time.

---

## 📷 Demo Output (Concept)

| Original Frame | Processed Frame |
|----------------|-----------------|
| Shows full frame | Face remains sharp, background blurred |

---

## ▶️ How to Run

1. Install dependencies:

```bash
pip install opencv-python numpy
