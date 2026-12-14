# Food-101 Image Classification

## Project Overview

This project compares two deep learning models for food image classification using a 20-class subset of the Food-101 dataset.

The models are:

1. **CNN from Scratch:** A convolutional neural network trained using randomly initialized weights.
2. **ResNet50 Transfer Learning:** A ResNet50 model pretrained on ImageNet and adapted for 20 food categories.

The objective is to compare the performance of training a CNN from scratch against using transfer learning.

## Dataset

The project uses 20 categories from Food-101, with 1,000 images per category.

- Training: 12,000 images
- Validation: 3,000 images
- Testing: 5,000 images
- Total: 20,000 images

The dataset is divided into the same training, validation, and testing splits for both models.

### Selected Categories

- Apple pie
- Baby back ribs
- Cheesecake
- Chicken curry
- Chicken wings
- Chocolate cake
- French fries
- Hamburger
- Hot dog
- Ice cream
- Lasagna
- Macaroni and cheese
- Nachos
- Omelette
- Pancakes
- Pizza
- Ramen
- Spaghetti bolognese
- Sushi
- Waffles

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Food101Classification
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Dataset Preparation

Download the Food-101 dataset from its official source or the course-provided Kaggle source.

Extract the dataset according to the directory structure expected by `prepare_dataset.py`.

Run:

```bash
python prepare_dataset.py
```

See the dataset preparation script for the expected input paths and output directory.

## Training

Open and run:

```text
notebooks/food101_classification.ipynb
```

The notebook contains the dataset preparation, model training, and evaluation workflow for both models.

## Evaluation

The project evaluates both models using:

- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion matrices
- Training and validation learning curves

## Results

| Model | Test Accuracy | Macro F1 |
|---|---:|---:|
| CNN from Scratch | 29.86% | 0.283 |
| ResNet50 | 81.50% | 0.814 |

ResNet50 outperformed the CNN trained from scratch by 51.64 percentage points in test accuracy.

## Technologies

- Python
- PyTorch
- Torchvision
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Reproducibility

The experiment uses a random seed of 42 and the same data partitions for both models. See the notebook and scripts for the exact model configurations and training settings.

To reproduce the reported results, follow the installation, dataset preparation, training, and evaluation instructions above.