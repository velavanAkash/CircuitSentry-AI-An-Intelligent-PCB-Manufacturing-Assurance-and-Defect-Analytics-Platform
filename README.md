# CircuitSentry AI – An AI Intelligent PCB Manufacturing Assurance & Defect Analytics Platform

## Project Overview

CircuitSentry AI is an AI-powered PCB inspection and defect analytics project in the Electronics Manufacturing and Artificial Intelligence (AI/ML) domain.

The project analyses Printed Circuit Board (PCB) images using Machine Learning, Deep Learning, Computer Vision and Natural Language Processing to identify potential manufacturing defects, compare PCB images with defect-free reference templates and generate intelligent inspection reports.

The project explores an Automated Optical Inspection (AOI)-inspired workflow to support manufacturing quality assurance and defect analysis.

---

## Industry

Electronics Manufacturing Services (EMS) & Electronics System Design and Manufacturing (ESDM) / Artificial Intelligence (AI/ML).

**Industry Reference:** Kaynes Technology India Limited.

---

## Problem Statement

PCB manufacturing defects such as open circuits, short circuits, mouse bites, spurs, excess copper and pinholes can affect electrical connectivity, product reliability and manufacturing quality.

Manual inspection can require considerable time and effort, particularly when analysing large volumes of PCB images. Identifying defect patterns, comparing boards with reference images and preparing inspection reports can also be challenging.

CircuitSentry AI aims to address these challenges by developing an intelligent PCB inspection system that predicts potential defects, identifies suspicious image regions and generates automated quality inspection reports.

---

## Proposed Solution

CircuitSentry AI combines multiple AI/ML technologies to develop an integrated PCB inspection workflow.

The project uses:

- Machine Learning models for feature-based defect prediction.
- Deep Learning architectures for PCB defect classification.
- Computer Vision techniques for reference-based image comparison and suspicious-region identification.
- NLP techniques for defect knowledge retrieval and automated reporting.
- BLIP image captioning for supplementary image descriptions.

The system also supports user-uploaded PCB images for inspection.

---

## Dataset

### Dataset Name
DeepPCB – PCB Defect Detection Dataset

### Dataset Source
[DeepPCB Dataset]((https://platform.ultralytics.com/ultralytics/datasets/deeppcb))

The dataset contains PCB test images, defect-free template images and annotation files containing defect bounding-box information.

### Defect Categories

1. Open
2. Short
3. Mousebite
4. Spur
5. Copper
6. Pin-hole

The official test dataset is kept separate from the training and validation workflow for evaluation.

---

## Project Workflow

The project follows this structured workflow:

```text
Industry Selection
        ↓
Problem Identification
        ↓
Dataset Collection
        ↓
Data Preprocessing
        ↓
Exploratory Data Analysis
        ↓
Machine Learning
        ↓
Deep Learning
        ↓
Computer Vision
        ↓
Natural Language Processing
        ↓
Model Evaluation
        ↓
Integrated PCB Inspection
        ↓
Inspection Reports
```

---

## Implementation & Analysis

### 1. Data Collection & Preprocessing

- DeepPCB dataset loading and validation.
- Image and annotation verification.
- Image preprocessing and transformation.
- Dataset split preparation.

### 2. Exploratory Data Analysis

- Dataset overview and image dimensions.
- Defect-class distribution.
- Annotation and bounding-box analysis.
- Image intensity and contrast analysis.
- Defect distribution visualization.

### 3. Machine Learning

Implemented models:

- Random Forest Classifier
- Extra Trees Classifier
- Support Vector Machine (SVM)

Feature extraction includes image statistics, histogram features, edge density and template-difference features.

### 4. Deep Learning

Implemented CNN-based architectures:

- Original ResNet-18
- Improved ResNet-18
- Regularized ResNet-18

The models are used for multi-label PCB defect classification.

### 5. Computer Vision

Implemented techniques:

- ORB feature detection and matching.
- RANSAC-based image alignment.
- CLAHE contrast enhancement.
- Absolute image differencing.
- Gaussian filtering and Otsu thresholding.
- Morphological operations.
- Connected component analysis.
- SSIM-based image similarity.

### 6. Natural Language Processing

- TF-IDF vectorization.
- N-gram-based knowledge retrieval.
- Cosine similarity.
- Defect descriptions and recommended actions.
- Automated inspection report generation.
- BLIP-based supplementary image captioning.

---

## Integrated PCB Inspection

The final implementation combines the trained ML and DL models with Computer Vision and NLP components.

The inspection workflow supports:

- Uploading a PCB test image.
- Providing an optional defect-free reference image.
- Predicting potential defect categories.
- Visualizing defect probability scores.
- Identifying suspicious image regions when a reference is available.
- Generating an NLP-based inspection report.
- Saving structured inspection results in JSON format.

**Note:** Current classification predictions are image-level, while Computer Vision identifies suspicious regions. Region-level defect classification is a planned enhancement.

---

## Model Evaluation

The project evaluates the implemented ML and DL models using:

- Precision
- Recall
- F1-score
- Classification reports
- Multi-label confusion matrices
- Hamming loss

Model comparison and final performance metrics will be documented after evaluation on the official test dataset.

---

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- PyTorch
- OpenCV
- Pillow
- TF-IDF
- BLIP
- Jupyter Notebook

---

## Project Folder Structure

```text
CircuitSentry-AI/
│
├── Dataset/
│   └── dataset_info.md
│
├── Notebook/
│   └── CircuitSentry_AI_Implementation.ipynb
│
├── Python/
│   ├── data_loading.py
│   ├── data_preprocessing.py
│   ├── machine_learning.py
│   ├── deep_learning.py
│   ├── computer_vision.py
│   ├── nlp_reporting.py
│   └── pcb_inspection.py
│
├── Visualizations/
│   ├── eda/
│   ├── model_comparison/
│   ├── training_results/
│   └── predictions/
│
├── Documentation/
│   └── Project_Report.pdf
│
├── requirements.txt
└── README.md
```

---

## Current Project Scope

The current implementation focuses on:

```text
Dataset Understanding
        ↓
Data Preprocessing & EDA
        ↓
ML & DL Model Development
        ↓
Computer Vision Inspection
        ↓
NLP-Based Reporting
        ↓
Integrated PCB Analysis
```

The project is an industry-oriented prototype based on the DeepPCB dataset. It is not yet a validated production-line AOI deployment.

---

## Future Enhancements

- Defect-specific localization using object detection and segmentation.
- Support for additional PCB assembly defects.
- Industrial camera integration.
- Real-time production-line inspection.
- Interactive quality inspection dashboard.
- Inspection history and manufacturing traceability.

---

## Author

**Name:** Velavan P D

**Domain:** Artificial Intelligence & Machine Learning

**Project:** CircuitSentry AI

**Application Area:** Electronics Manufacturing Quality Assurance

---

*Building intelligent inspection solutions for smarter electronics manufacturing.*
