import pandas as pd
import joblib

def compute_similarity_metrics(name1, name2):
    """Compute similarity metrics for the given names."""
    raise NotImplementedError(
        "compute_similarity_metrics is no longer used for API predictions; "
        "we predict using precomputed feature columns in the input CSV."
    )

def load_model(model_path):
    """Load the trained model from the specified path."""
    return joblib.load(model_path)

def preprocess_row(row):
    """Preprocess a single row of data in the same way as the training data."""
    row_data = row.drop(['name1', 'name2'])  # Drop name columns for model input
    return row_data.values.reshape(1, -1)  # Reshape for prediction

def predict_label(model, input_row):
    """Use the model to predict a label for the input row."""
    # Make sure input_row is a DataFrame with the correct feature names
    input_df = pd.DataFrame(input_row, columns=model.feature_names_in_)
    prediction = model.predict(input_df)
    return prediction[0]

def compare_names(input_file):
    # Load the trained model
    model = load_model('db/best_random_forest_model.pkl')
    if model is None:
        print("Error: Model not found at the specified path.")
        return

    # Load the dataset (should already include feature columns from calculate_ratios.py)
    data = pd.read_csv(input_file)

    # Check for missing values and handle them
    if data.isnull().sum().any():
        print("Missing values detected. Filling with 0.")
        data.fillna(0, inplace=True)

    required_features = list(model.feature_names_in_)
    missing = [c for c in required_features if c not in data.columns]
    if missing:
        raise ValueError(f"Input file is missing required feature columns: {missing}")

    # Predict in a vectorized way (fast) using the precomputed feature columns.
    X = data[required_features]
    preds = model.predict(X)

    results_df = data[['name1', 'name2']].copy()
    results_df['predicted_label'] = preds

    # Display the results
    print("Predictions for rows where names start with the same character:")
    print(results_df)

    # Optionally, save the predictions to a new CSV file
    results_df.to_csv("db/filtered_predictions2.csv", index=False)
    print("Filtered predictions saved as 'filtered_predictions2.csv'.")
    matched_names=[]    # Print name2 if the prediction value is 'y'
    for index, row in results_df.iterrows():
        if row['predicted_label'] == 'y':
            print("matched_names:",row['name2'])
            matched_names.append(row['name2'])
    return matched_names  
# compare_names("db/data1.csv")  
# # Run the main function with the input file path
# if __name__ == "__main__":
#     input_file_path = input("Enter the path to the CSV file for predictions: ")
#     main(input_file_path)
