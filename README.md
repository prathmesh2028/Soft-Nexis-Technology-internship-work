# SoftNexis Technology Internship - Machine Learning Tasks

This repository contains six beginner-friendly Python machine learning tasks completed during the SoftNexis Technology internship. The exercises cover data exploration, linear regression, model evaluation, train/test splitting, K-Nearest Neighbors classification, feature scaling, classification reports, and confusion matrices.

The work is divided into two projects:

1. **Student Performance Predictor** - predict student exam scores from study hours.
2. **Iris Flower Classifier** - classify Iris flowers into their species using measured features.

## Table of Contents

- [Task Summary](#task-summary)
- [Project 1: Student Performance Predictor](#project-1-student-performance-predictor)
- [Project 2: Iris Flower Classifier](#project-2-iris-flower-classifier)
- [Repository Structure](#repository-structure)
- [Requirements](#requirements)
- [Setup and Installation](#setup-and-installation)
- [Running the Tasks](#running-the-tasks)
- [Expected Results](#expected-results)
- [Concepts Covered](#concepts-covered)
- [Notes](#notes)

## Task Summary

| Task | Project | Script | Objective |
|---|---|---|---|
| 1 | Student Performance Predictor | [`Task_1/student_performance_task1.py`](Task_1/student_performance_task1.py) | Create and explore a small study-hours dataset. |
| 2 | Student Performance Predictor | [`Task_2/linear_regression.py`](Task_2/linear_regression.py) | Split the data and train a linear regression model. |
| 3 | Student Performance Predictor | [`Task_3/evaluate_predictions.py`](Task_3/evaluate_predictions.py) | Calculate MAE and compare actual with predicted scores. |
| 4 | Iris Flower Classifier | [`Task_4/iris_train_test_split.py`](Task_4/iris_train_test_split.py) | Load the Iris dataset and create a stratified split. |
| 5 | Iris Flower Classifier | [`Task_5/iris_knn_classifier.py`](Task_5/iris_knn_classifier.py) | Train a K-Nearest Neighbors classifier. |
| 6 | Iris Flower Classifier | [`Task_6/iris_feature_scaling_evaluation.py`](Task_6/iris_feature_scaling_evaluation.py) | Compare scaled and unscaled KNN models and inspect their performance. |

## Project 1: Student Performance Predictor

### Task 1: Load and Explore the Data

**File:** [`Task_1/student_performance_task1.py`](Task_1/student_performance_task1.py)

This task creates a synthetic dataset containing 10 study-hour values and their corresponding exam scores.

The script demonstrates:

- Creating a pandas `DataFrame`
- Displaying the complete dataset
- Showing the first five rows with `head()`
- Checking for missing values with `isnull().sum()`
- Reviewing descriptive statistics with `describe()`

The dataset uses the following columns:

| Column | Description |
|---|---|
| `Hours` | Hours spent studying |
| `Score` | Exam score |

### Task 2: Train a Linear Regression Model

**File:** [`Task_2/linear_regression.py`](Task_2/linear_regression.py)

This task separates the feature and target, splits the dataset into training and testing sets, and trains a `LinearRegression` model.

Configuration:

- Feature: `Hours`
- Target: `Score`
- Training data: 80%
- Testing data: 20%
- Random state: `42`

The script prints the learned coefficient and intercept, compares actual and predicted scores for the test data, and predicts the score for a student who studies 7 hours.

### Task 3: Evaluate the Model

**File:** [`Task_3/evaluate_predictions.py`](Task_3/evaluate_predictions.py)

This task evaluates the linear regression model using Mean Absolute Error (MAE). MAE measures the average absolute difference between actual and predicted exam scores.

The script also:

- Uses an 80/20 train/test split with `random_state=42`
- Creates an actual-versus-predicted results table
- Predicts the score for 4.5 study hours

## Project 2: Iris Flower Classifier

### Task 4: Prepare the Dataset and Train/Test Split

**File:** [`Task_4/iris_train_test_split.py`](Task_4/iris_train_test_split.py)

This task loads the built-in Iris dataset from scikit-learn and creates a 70/30 stratified train/test split.

Dataset details:

- 150 total samples
- 105 training samples
- 45 testing samples
- 4 numerical features
- 3 flower species

Features:

- Sepal length
- Sepal width
- Petal length
- Petal width

Species:

- `setosa`
- `versicolor`
- `virginica`

The split uses `random_state=1` and `stratify=y` so every species is proportionally represented.

### Task 5: Train a K-Nearest Neighbors Classifier

**File:** [`Task_5/iris_knn_classifier.py`](Task_5/iris_knn_classifier.py)

This task trains a `KNeighborsClassifier` with `n_neighbors=3`.

The script:

- Loads and splits the Iris dataset using the same configuration as Task 4
- Fits the KNN model on the training data
- Predicts labels for the test data
- Displays the first 10 predictions beside the actual labels
- Calculates test accuracy

### Task 6: Feature Scaling and Model Evaluation

**File:** [`Task_6/iris_feature_scaling_evaluation.py`](Task_6/iris_feature_scaling_evaluation.py)

This task compares a KNN model trained on the original Iris features with a model trained on scaled features.

The scaler used is `MinMaxScaler`, which transforms each feature to a range between 0 and 1. The scaler is fitted only on training data and then applied to both the training and testing sets to avoid training-data leakage.

The task reports:

- Accuracy for the original KNN model
- Accuracy for the scaled KNN model
- Precision, recall, F1-score, and support
- A confusion matrix

## Repository Structure

```text
SoftNexis Technology/
├── Task_1/
│   └── student_performance_task1.py
├── Task_2/
│   └── linear_regression.py
├── Task_3/
│   └── evaluate_predictions.py
├── Task_4/
│   └── iris_train_test_split.py
├── Task_5/
│   └── iris_knn_classifier.py
├── Task_6/
│   └── iris_feature_scaling_evaluation.py
└── README.md
```

## Requirements

- Python 3
- pandas
- scikit-learn

## Setup and Installation

Open a terminal in the repository directory and create a virtual environment:

### Windows

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pandas scikit-learn
```

If PowerShell blocks virtual-environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Running the Tasks

Run each script from the repository root.

### Windows PowerShell

```powershell
python .\Task_1\student_performance_task1.py
python .\Task_2\linear_regression.py
python .\Task_3\evaluate_predictions.py
python .\Task_4\iris_train_test_split.py
python .\Task_5\iris_knn_classifier.py
python .\Task_6\iris_feature_scaling_evaluation.py
```

The scripts print their results directly in the terminal.

## Expected Results

### Student Performance Predictor

Task 2:

- Linear regression slope (coefficient): approximately `6.78`
- Linear regression intercept: approximately `27.06`
- Predicted score for 7 study hours: approximately `74.55`

Task 3:

- Mean Absolute Error: approximately `2.25` points
- Predicted score for 4.5 study hours: approximately `57.59`

The test set contains two observations:

| Hours Studied | Actual Score | Predicted Score |
|---:|---:|---:|
| 2 | 45 | 40.63 |
| 9 | 88 | 88.12 |

### Iris Flower Classifier

Task 4:

- 105 training samples
- 45 testing samples
- Stratified 70/30 split

Tasks 5 and 6:

- Test accuracy: `97.78%`
- The original and MinMax-scaled KNN models both achieve `97.78%` accuracy in this split
- The scaled model correctly classifies 44 of 45 test samples
- One `virginica` sample is classified as `versicolor`

The scaled model's confusion matrix is:

```text
[[15  0  0]
 [ 0 15  0]
 [ 0  1 14]]
```

The rows represent the actual species and the columns represent predicted species: setosa, versicolor, and virginica.

## Concepts Covered

- Data creation and loading
- DataFrame exploration
- Missing-value checks
- Descriptive statistics
- Feature and target separation
- Train/test splitting
- Reproducibility with random states
- Stratified sampling
- Linear regression
- Regression coefficients and intercept
- Mean Absolute Error
- K-Nearest Neighbors classification
- Feature scaling with `MinMaxScaler`
- Test accuracy
- Classification reports
- Precision, recall, F1-score, and support
- Confusion matrices
- Comparing model performance

## Notes

- The student-performance dataset is synthetic and is intended only for machine-learning practice.
- Model results may vary if library versions or split configuration are changed.
- The Iris dataset is built into scikit-learn, so no external dataset download is required.
- Random states make the splits reproducible across runs.
