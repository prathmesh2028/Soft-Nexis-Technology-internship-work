
# Project 2: Flower Classifier
# Task 5: Train a K-Nearest Neighbors Classifier

# Step 1: Import libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Step 2: Load Iris dataset
iris = load_iris()

# Step 3: Separate features and labels
X = iris.data
y = iris.target

# Step 4: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.30,
    random_state=1,
    stratify=y
)

# Step 5: Create KNN classifier (K = 3)
knn = KNeighborsClassifier(n_neighbors=3)

# Step 6: Train the classifier
knn.fit(X_train, y_train)

# Step 7: Predict flower species
y_pred = knn.predict(X_test)

# Step 8: Calculate model accuracy
accuracy = knn.score(X_test, y_test)

# Step 9: Display results
print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])

print("\nFirst 10 predictions:", y_pred[:10])
print("Actual labels:       ", y_test[:10])

print(f"\nTest accuracy: {accuracy * 100:.2f}%")
