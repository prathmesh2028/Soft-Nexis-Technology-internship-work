
# Project 2: Flower Classifier
# Task 4: Prepare the Data (Train/Test Split)

# Step 1: Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import pandas as pd

# Step 2: Load the Iris dataset
iris = load_iris()

# Step 3: Separate features and labels
X = iris.data
y = iris.target

# Step 4: Display dataset information
print("Total samples:", len(X))
print("Features:", iris.feature_names)
print("Flower species:", iris.target_names)

# Step 5: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=1,
    stratify=y
)

# Step 6: Display training and testing information
print("\n--- Dataset Split Results ---")

print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])

print("Training labels:", y_train.shape[0])
print("Testing labels:", y_test.shape[0])

print("\nTask 4 completed successfully!")
