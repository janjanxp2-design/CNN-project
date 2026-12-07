[README_Real_vs_AI_Images.md](https://github.com/user-attachments/files/35973566/README_Real_vs_AI_Images.md)
# CNN-project
This is my second project of cnn
# Real vs AI-Generated Image Classification

This project uses a Convolutional Neural Network (CNN) to classify images as real or AI-generated.

## Project Overview

The notebook builds and trains a binary image classification model using TensorFlow and Keras. The model predicts whether an input image belongs to the `REAL` or `FAKE` class.

### Classes

- **REAL** — Real images
- **FAKE** — AI-generated images

## Dataset

The notebook extracts a ZIP dataset and loads images from the training and test folders.

Expected folder structure:

```text
dataset/
├── train/
│   ├── FAKE/
│   └── REAL/
└── test/
    ├── FAKE/
    └── REAL/
```

The training folder is divided into training and validation sets:

- Training images: 80,000
- Validation images: 20,000
- Validation split: 20%

The notebook resizes images to 32 × 32 pixels and uses a batch size of 32.

## Project Workflow

### 1. Import Libraries

The notebook uses:

- TensorFlow and Keras
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Keras callbacks

### 2. Extract the Dataset

The dataset is extracted from a ZIP file before loading the images.

### 3. Load and Prepare Images

Images are loaded from the `train` folder. The training data is divided into training and validation sets. The notebook also checks image files and removes corrupted files if any are found.

The saved notebook output reports that **0 corrupted files** were found.

### 4. View Sample Images

The notebook displays sample images from both classes, `FAKE` and `REAL`.

### 5. Build the CNN Model

The CNN model contains:

- Input layer with image size 32 × 32 × 3
- Rescaling layer to normalize pixel values
- Data augmentation using random horizontal flipping and random rotation
- Three convolutional blocks with 32, 64, and 128 filters
- Batch normalization
- Max pooling layers
- Flatten layer
- Dense layer with 128 units and ReLU activation
- Dropout layer with a rate of 0.4
- Output layer with 1 unit and Sigmoid activation

### 6. Train the Model

The model is configured with these settings:

| Setting | Value |
|---|---|
| Image size | 32 × 32 |
| Batch size | 32 |
| Maximum epochs | 40 |
| Optimizer | Adam |
| Loss function | Binary Crossentropy |
| Metric | Accuracy |
| Validation split | 20% |
| Prediction threshold | 0.5 |

The notebook imports and defines `EarlyStopping`, `ModelCheckpoint`, and `ReduceLROnPlateau` callbacks. However, the displayed `model.fit()` call does not pass these callbacks to training.

### 7. View Training Performance

The notebook plots training and validation accuracy and loss to show how the model performs during training.

### 8. Test the Model

The notebook loads the separate test dataset and evaluates the trained model.

Test results recorded in the notebook:

| Metric | Result |
|---|---:|
| Test accuracy | 91.25% |
| Test loss | 0.2820 |

### 9. Classification Report

The saved notebook output reports:

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| FAKE | 0.86 | 0.99 | 0.92 | 10,000 |
| REAL | 0.99 | 0.83 | 0.90 | 10,000 |
| **Overall accuracy** |  |  | **0.91** | **20,000** |

The notebook also creates a confusion matrix to show correct and incorrect predictions for each class.

### 10. Save the Model

The trained model is saved as:

```text
real_vs_ai_model.keras
```

## Libraries and Tools

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab
- Google Drive

## Installation

Install the main libraries with:

```bash
pip install tensorflow numpy matplotlib seaborn scikit-learn
```

## How to Run

1. Open the notebook in Google Colab.
2. Upload or connect the dataset ZIP file to Google Drive.
3. Check that the ZIP file contains the expected `train` and `test` folders.
4. Update the ZIP file path in the notebook if needed.
5. Run the notebook cells from top to bottom.

The notebook currently uses this ZIP file path:

```text
/content/drive/MyDrive/CNN /data/archive (2).zip
```

Update this path if your ZIP file is stored somewhere else.

## Repository Structure

```text
real-vs-ai-image-classification/
│
├── README.md
└── real_vs_ai_images.ipynb
```

The dataset and trained model are not included in this structure. Add them separately if you want to share them.

## Important Notes

- The dataset is not included in this repository.
- The notebook uses Google Drive paths. Update them if you use another location.
- The accuracy values are taken from the saved notebook output. Results may change when training is repeated.
- The model uses 32 × 32 pixel images, as specified in the notebook.

## Conclusion

This project demonstrates how a CNN can be used to distinguish real images from AI-generated images. It covers dataset extraction, image preparation, data augmentation, CNN model building, training, testing, and evaluation.
