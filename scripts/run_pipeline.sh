#!/bin/bash

echo "=================================="
echo " Starting MLOps Pipeline Execution "
echo "=================================="

echo "-> 1. Data Collection"
python3 collect.py

echo "-> 2. Data Processing"
python3 process.py

echo "-> 3. Model Training"
python3 train.py

echo "-> 4. Model Evaluation"
python3 eval.py

echo "=================================="
echo " Pipeline Execution Completed !"
echo "=================================="
