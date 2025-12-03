# Deepfake Detection – Frame Extraction Module

This repository contains my contribution to a Deepfake Detection group project.  
My role focuses on **Frame Extraction & Data Handling**.

**Dataset is not included due to large size.
Place your dataset inside /dataset folder before running the project.**

---

## 📌 What This Module Does

- Loads videos from `dataset/real` and `dataset/fake`
- Extracts frames every 10 frames using OpenCV
- Saves frames in a structured format
- Generates a CSV file (`labels.csv`) with:
  - `0` = Real
  - `1` = Fake


## ▶️ How to Run

Install OpenCV : pip install opencv-python

Run script : python extract_frames.py

---

## 📄 Output Example (labels_sample.csv)

frame_path,label
frames/real/real1/frame_0000.jpg,0
frames/fake/fake1/frame_0000.jpg,1

---

## 🖼 Example Frames

Samples are included in the `samples/` folder.

---

## 👩‍💻 My Contribution

This module prepares training data for the deepfake classifier by:
- Extracting consistent frames
- Structuring the dataset
- Labeling images correctly
- Ensuring data is ready for preprocessing + model training

---
