import os
import pandas as pd
from sklearn.datasets import load_iris

def main():
    os.makedirs('data/raw', exist_ok=True)
    print("Collecting Iris dataset...")
    iris = load_iris()
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df['target'] = iris.target
    
    file_path = 'data/raw/iris.csv'
    df.to_csv(file_path, index=False)
    print(f"Data saved to {file_path} (shape: {df.shape})")

if __name__ == '__main__':
    main()
