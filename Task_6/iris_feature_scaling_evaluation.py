
# SoftNexis Technology Internship
# Project 2: Flower Classifier
# Task 6: Feature Scaling and Model Evaluation

# Step 1: Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import classification_report, confusion_matrix

# Step 2: Load the Iris dataset
iris = load_iris()

# Step 3: Separate features and labels
X = iris.data
y = iris.target

# Step 4: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.30,
    random_state=1,
    stratify=y
)

# Step 5: Train the original KNN model (without scaling)
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Calculate original accuracy
original_accuracy = knn.score(X_test, y_test)

# Step 6: Apply MinMaxScaler
scaler = MinMaxScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Step 7: Train a new KNN model using scaled data
knn_scaled = KNeighborsClassifier(n_neighbors=3)
knn_scaled.fit(X_train_scaled, y_train)

# Step 8: Make predictions
y_pred_scaled = knn_scaled.predict(X_test_scaled)

# Step 9: Calculate scaled model accuracy
new_accuracy = knn_scaled.score(X_test_scaled, y_test)

# Step 10: Compare model performance
print("========== MODEL ACCURACY ==========")

print(f"Original KNN Accuracy: {original_accuracy * 100:.2f}%")
print(f"Scaled KNN Accuracy:   {new_accuracy * 100:.2f}%")

# Step 11: Display classification report
print("\n========== CLASSIFICATION REPORT ==========")

print(classification_report(
    y_test,
    y_pred_scaled,
    target_names=iris.target_names
))

# Step 12: Display confusion matrix
print("\n========== CONFUSION MATRIX ==========")

print(confusion_matrix(y_test, y_pred_scaled))
