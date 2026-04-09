import os
import json
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report
import joblib

def main():
    os.makedirs('metrics', exist_ok=True)
    print("Evaluating model...")
    
    test_df = pd.read_csv('data/processed/test.csv')
    X_test = test_df.drop(columns=['target'])
    y_test = test_df['target']
    
    model = joblib.load('models/model.pkl')
    predictions = model.predict(X_test)
    
    acc = accuracy_score(y_test, predictions)
    report = classification_report(y_test, predictions, output_dict=True)
    
    metrics = {
        'accuracy': acc,
        'classification_report': report
    }
    
    metrics_path = 'metrics/metrics.json'
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=4)
        
    print(f"Evaluation complete. Accuracy: {acc:.4f}. Metrics saved to {metrics_path}")

if __name__ == '__main__':
    main()
