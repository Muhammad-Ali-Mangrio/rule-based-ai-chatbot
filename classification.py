from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix

def main():
    print("=== DecodeLabs AI Track: Project 2 - Data Classification ===\n")
    
    # 1. Load Dataset
    iris = load_iris()
    X, y = iris.data, iris.target
    target_names = iris.feature_names, iris.target_names
    
    print(f"Dataset Loaded: {X.shape[0]} samples, {X.shape[1]} features.")

    # 2. Train-Test Split (80% Train, 20% Test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # 3. Feature Scaling (StandardScaler)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 4. Model Training (K-Nearest Neighbors, K=5)
    k = 5
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train_scaled, y_train)

    # 5. Model Evaluation
    y_pred = model.predict(X_test_scaled)

    print("\n--- Confusion Matrix ---")
    print(confusion_matrix(y_test, y_pred))
    
    print("\n--- Classification Report ---")
    print(classification_report(y_test, y_pred, target_names=iris.target_names))

if __name__ == "__main__":
    main()