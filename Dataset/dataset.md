# Dataset Documentation – CircuitSentry AI

## 1. Dataset Overview

CircuitSentry AI uses the **DeepPCB dataset** for Printed Circuit Board (PCB) defect detection and inspection.

DeepPCB is a PCB inspection dataset containing test PCB images, defect-free template images, and annotation files. It is used to study automated PCB defect detection by comparing defective PCB images against their corresponding reference images.

**Dataset Name:** DeepPCB  
**Domain:** Electronics Manufacturing / PCB Quality Inspection  
**Task:** PCB Defect Detection and Classification  
**Source:** [DeepPCB – Dataset]((https://platform.ultralytics.com/ultralytics/datasets/deeppcb))

## 2. Dataset Structure

The DeepPCB dataset contains three important components:

| Component | Description |
|---|---|
| Test Images | PCB images containing manufacturing defects |
| Template Images | Corresponding defect-free PCB reference images |
| Annotation Files | Text files containing defect labels and bounding-box coordinates |

### Original Dataset Organization

```text
DeepPCB/
│
└── PCBData/
    ├── group00000/
    │   ├── 00041000/
    │   │   ├── 00041000.test.jpg
    │   │   ├── 00041000_temp.jpg
    │   │   └── 00041000.txt
    │   │
    │   └── ...
    │
    └── ...
```

*Note: The directory names above illustrate the general organization. Refer to the official dataset for the complete structure.*

## 3. Defect Categories

The dataset contains six major PCB defect categories.

| No. | Defect Class | Description |
|---|---|---|
| 1 | Open | An unwanted break in a PCB conductive track |
| 2 | Short | An unintended electrical connection between conductive tracks |
| 3 | Mousebite | Small irregular cuts or missing portions along a PCB edge or track |
| 4 | Spur | An unwanted extension of copper from a conductive track |
| 5 | Copper | Unwanted copper regions or irregular copper patterns |
| 6 | Pin-hole | Small holes or voids in copper regions |

These defect categories are used to develop and evaluate the project's defect inspection workflow.

## 4. Data Preprocessing

The dataset undergoes preprocessing before model development.

The preprocessing workflow includes:

- Loading test PCB images and corresponding template images.
- Reading and parsing annotation text files.
- Extracting defect labels and bounding-box coordinates.
- Validating image and annotation correspondence.
- Preparing image data for machine learning and deep learning.
- Applying image transformations and normalization where required.
- Generating image-based features for traditional ML models.

## 5. Dataset Analysis (EDA)

Exploratory Data Analysis is performed to understand the dataset before model training.

The analysis includes:

- Dataset structure and file organization.
- Number and distribution of defect categories.
- Image dimensions and image properties.
- Annotation and bounding-box analysis.
- Sample test and template image visualization.
- Defect distribution visualization.
- Identification of missing or inconsistent annotation data.

EDA helps understand the dataset and supports informed preprocessing and model-development decisions.

## 6. Dataset Usage in CircuitSentry AI

The DeepPCB dataset supports multiple components of the project.

| Project Component | Dataset Usage |
|---|---|
| Machine Learning | Extracted image and template features for defect prediction |
| Deep Learning | CNN-based multi-label PCB defect classification |
| Computer Vision | Test and template image comparison to identify suspicious regions |
| NLP | Defect-related knowledge retrieval and automated inspection reporting |

The computer-vision component uses image alignment, image differencing, thresholding, and morphological operations to identify candidate defect regions.

## 7. Dataset Download Instructions

The complete dataset is not stored in this GitHub repository because of its size.

To obtain the dataset:

1. Visit the official [DeepPCB GitHub repository](https://github.com/tangsanli5201/DeepPCB).
2. Download or clone the dataset using the instructions provided by its maintainers.
3. Extract the dataset into your local project directory.
4. Ensure that the `PCBData` folder is available.
5. Update the dataset path in the project notebook according to your local environment.

Example:

```python
from pathlib import Path

dataset_path = Path("path/to/DeepPCB-master")
pcb_data_path = dataset_path / "PCBData"

if not pcb_data_path.exists():
    raise FileNotFoundError("PCBData directory not found.")
```

## 8. Dataset Split and Evaluation

The training portion of the dataset is divided into training and validation subsets for model development.

The validation subset is used for model monitoring and comparison.

The official test set should remain separate and untouched during training and model selection to support an unbiased final evaluation.

## 9. Important Notes

- The original DeepPCB dataset is maintained by its respective authors.
- This project uses DeepPCB for educational and research purposes.
- The complete dataset is not uploaded to this repository.
- Users must download the dataset from its official source.
- Dataset annotations should be preserved to maintain correct defect labels and bounding-box information.
- Dataset licensing and usage conditions should be checked in the original repository before redistribution or commercial use.

## 10. Reference

**Original Dataset:** DeepPCB – A Dataset for PCB Defect Detection

Repository: https://github.com/tangsanli5201/DeepPCB

**Project:** CircuitSentry AI – Intelligent PCB Manufacturing Assurance & Defect Analytics

**Author:** Velavan P D
