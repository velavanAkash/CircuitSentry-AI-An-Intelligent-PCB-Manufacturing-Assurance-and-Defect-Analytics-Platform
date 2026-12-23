# Model Documentation – CircuitSentry AI

## 1. Overview

CircuitSentry AI uses Machine Learning and Deep Learning techniques to support automated Printed Circuit Board (PCB) defect inspection and classification.

The project explores multiple models to identify potential PCB defects and compare their performance.

The model development process focuses on extracting useful image features, learning defect patterns, and evaluating classification performance.

## 2. Machine Learning Models

Traditional Machine Learning models are used to predict PCB defects based on extracted image features.

The following algorithms are implemented:

| Model | Description |
|---|---|
| Random Forest | Uses multiple decision trees to improve prediction performance and reduce overfitting. |
| Extra Trees | Uses randomized decision trees to learn patterns from extracted PCB image features. |
| Support Vector Machine (SVM) | Identifies decision boundaries for classifying PCB defect patterns. |

### Feature Extraction

The ML models use image-based features, including:

- Image statistical features.
- Intensity and histogram information.
- Edge-based features.
- Test and template image difference features.

### Multi-label Classification

The project uses a multi-label classification approach to support the identification of multiple defect categories in a PCB image.

## 3. Deep Learning Models

Convolutional Neural Networks (CNNs) are used to learn visual patterns from PCB images.

The project implements ResNet-18-based architectures.

| Model | Description |
|---|---|
| Original ResNet-18 | Baseline CNN architecture for PCB defect classification. |
| Improved ResNet-18 | Modified ResNet-18 architecture with improvements to the baseline implementation. |
| Regularized ResNet-18 | ResNet-18 implementation incorporating regularization techniques to help reduce overfitting. |

### Deep Learning Approach

- Image preprocessing and normalization.
- CNN-based feature learning.
- Multi-label defect classification.
- Model training and validation.
- Performance evaluation.

The CNN models perform image-level multi-label classification. They do not independently assign defect classes to individual detected regions.

## 4. Model Training and Evaluation

The models are trained using the training dataset and monitored using the validation dataset.

Evaluation focuses on:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- Training and validation loss.
- Model comparison.

Actual evaluation results should be added after completing the final testing process.

## 5. Model Checkpoints

Trained model checkpoints are generated during model development.

The checkpoints may include:

| Model Category | Model Checkpoints |
|---|---|
| Machine Learning | Random Forest, Extra Trees, SVM |
| Deep Learning | Original ResNet-18 |
| Deep Learning | Improved ResNet-18 |
| Deep Learning | Regularized ResNet-18 |

Model files may use formats such as `.pkl`, `.joblib`, `.pth`, or `.pt`, depending on the implementation.

**Note:** Large model checkpoints are maintained separately from the GitHub source repository when they exceed repository upload limits.

## 6. Model Storage

The project maintains model documentation and source code in GitHub.

Large trained model files can be hosted using external model storage platforms such as:

- Hugging Face Hub
- Google Drive
- Git LFS

Download links can be added here once the trained checkpoints are uploaded.

**Model Download Link:** To be updated.

## 7. Model Usage

The trained models are intended to support the integrated PCB inspection workflow.

The general inference process includes:

1. Load the trained model.
2. Provide a PCB test image.
3. Preprocess the image.
4. Extract relevant features or CNN representations.
5. Generate defect predictions.
6. Evaluate and interpret the prediction results.
7. Integrate the results into the inspection workflow.

## 8. Future Improvements

Potential improvements include:

- Exploring advanced CNN architectures.
- Object detection for defect localization.
- Semantic segmentation for pixel-level defect identification.
- Model optimization for faster inference.
- Deployment through a user-friendly inspection application.
- Integration with industrial automated optical inspection (AOI) systems.

## 9. Important Notes

- All models are developed as part of the CircuitSentry AI project.
- Model performance should be evaluated using appropriate validation and test data.
- The official test dataset should remain separate from training and model selection.
- Model checkpoints are not necessarily included in this repository.
- The project is a research and development prototype, not a production-certified industrial inspection system.

---

**Project:** CircuitSentry AI – Intelligent PCB Manufacturing Assurance & Defect Analytics

**Author:** Velavan P D

**Link of models:** https://drive.google.com/drive/folders/1bG019r-b1TbQKaYgaLqlQS1Kg92hpjyc?usp=sharing
