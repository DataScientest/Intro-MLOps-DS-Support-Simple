import pandas as pd
import joblib

def main():
    print("Loading model for prediction...")
    try:
        model = joblib.load('models/model.pkl')
    except FileNotFoundError:
        print("Model not found. Please train the model first.")
        return

    # Dummy sample (sepal length, sepal width, petal length, petal width)
    sample_data = [[5.1, 3.5, 1.4, 0.2]]
    sample_df = pd.DataFrame(sample_data, columns=[
        'sepal length (cm)', 'sepal width (cm)', 
        'petal length (cm)', 'petal width (cm)'
    ])
    
    prediction = model.predict(sample_df)
    target_names = ['setosa', 'versicolor', 'virginica']
    
    print(f"Sample data: {sample_data[0]}")
    print(f"Predicted class: {prediction[0]} ({target_names[prediction[0]]})")

if __name__ == '__main__':
    main()
