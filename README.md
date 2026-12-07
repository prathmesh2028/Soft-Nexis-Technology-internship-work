# SoftNexis Technology Internship Tasks

A collection of beginner-friendly machine learning exercises completed during my SoftNexis Technology internship.

## Projects

### Project 1: Student Performance Predictor

This project explores a small study-hours dataset, trains a linear regression model, and evaluates its predictions.

| Task | Script | Description |
|---|---|---|
| 1 | [`Task_1/student_performance_task1.py`](Task_1/student_performance_task1.py) | Loads a 10-row sample dataset and explores it with basic pandas operations. |
| 2 | [`Task_2/linear_regression.py`](Task_2/linear_regression.py) | Splits the data, trains a linear regression model, and predicts test scores. |
| 3 | [`Task_3/evaluate_predictions.py`](Task_3/evaluate_predictions.py) | Measures prediction error and compares actual scores with predicted scores. |

### Project 2: Flower Classifier

| Task | Script | Description |
|---|---|---|
| 4 | [`Task_4/iris_train_test_split.py`](Task_4/iris_train_test_split.py) | Loads the Iris dataset and creates a reproducible, stratified train/test split. |
| 5 | [`Task_5/iris_knn_classifier.py`](Task_5/iris_knn_classifier.py) | Trains a K-Nearest Neighbors classifier and measures flower prediction accuracy. |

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
└── README.md
```

## Requirements

- Python 3
- `pandas`
- `scikit-learn`

Install the dependencies:

```bash
python -m pip install pandas scikit-learn
```

## Running the Tasks

Run the scripts from the repository root:

```bash
python Task_1/student_performance_task1.py
python Task_2/linear_regression.py
python Task_3/evaluate_predictions.py
python Task_4/iris_train_test_split.py
python Task_5/iris_knn_classifier.py
```

## Example Results

**Student Performance Predictor**

- Task 2 uses a fixed `random_state=42` split and trains on 80% of the sample data.
- Task 3 reports Mean Absolute Error (MAE) and compares actual and predicted test scores.
- Task 2 can predict the score for 7 study hours; Task 3 can predict the score for 4.5 study hours.

**Iris Classifier**

- Task 4 loads 150 Iris samples, describes the four features and three flower species, and uses 70% of the data for training and 30% for testing with stratification.
- Task 5 trains a K-Nearest Neighbors classifier with `k=3` on the stratified split and reports `97.78%` test accuracy.

## Concepts Covered

- Data loading and exploration
- Missing-value and descriptive-statistics checks
- Feature and target separation
- Train/test splitting
- Stratified sampling
- Linear regression
- Mean Absolute Error
- K-Nearest Neighbors classification
- Model accuracy
- Actual-versus-predicted result comparison

## Notes

These exercises are for learning and demonstration. The Student Performance Predictor uses a synthetic dataset, so its predictions should not be treated as real-world student assessments.
