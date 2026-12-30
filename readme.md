# Customer Churn Prediction Using Artificial Neural Networks (ANN)

A machine learning project that uses an Artificial Neural Network (ANN) to predict whether a bank customer is likely to leave the bank or continue using its services.

## 1. Project Overview

Customer churn is an important challenge in the banking industry. Identifying customers who are likely to leave allows businesses to understand customer behaviour and take proactive retention measures.

This project implements an Artificial Neural Network using TensorFlow and Keras to perform binary classification on customer data and predict customer churn.

## 2. Problem Statement

The objective is to develop a neural network model that predicts whether a customer will exit the bank based on demographic, geographical and financial attributes.

**Target variable:** `Exited`

- `1` – Customer left the bank.
- `0` – Customer continued using the bank's services.

## 3. Dataset

The project uses the **Churn Modelling** dataset available on Kaggle.

- **Dataset source:** [Churn Modelling – Kaggle](https://www.kaggle.com/datasets/shrutimechlearn/churn-modelling)
- **Dataset publisher:** `shrutimechlearn`
- **Target column:** `Exited`

The dataset is not included in this repository. Please download it from the original Kaggle source and place `Churn_Modelling.csv` inside the `data/` directory.

Dataset attribution is provided to the original Kaggle publisher.

## 4. Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- TensorFlow
- Keras
- Jupyter Notebook

## 5. Project Workflow

The project follows these major steps:

1. Data loading and exploration
2. Data preprocessing
3. Encoding categorical variables
4. Feature scaling
5. Training and testing data preparation
6. Artificial Neural Network implementation
7. Model training
8. Model evaluation
9. Performance visualisation

## 6. ANN Architecture

The Artificial Neural Network consists of the following layers:

| Layer | Configuration | Activation |
|---|---|---|
| Input layer | 11 input features | — |
| Hidden layer 1 | 16 neurons | ReLU |
| Hidden layer 2 | 8 neurons | ReLU |
| Output layer | 1 neuron | Sigmoid |

The sigmoid activation function produces an output between 0 and 1, representing the predicted probability of customer churn.

## 7. Model Evaluation

The model's performance is explored through classification and visualisation techniques, including:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC
- Training and validation performance curves

Refer to the Jupyter Notebook for the implementation and actual evaluation results.

## Perceptron Visualization

The following visualization demonstrates how a Perceptron
classifies data points into two classes using a linear
decision boundary.

- Blue points: Class 0
- Red points: Class 1
- Green line: Decision Boundary

![Perceptron Decision Boundary](perceptron_plot.png.png)

The visualization was generated using Python, NumPy,
Matplotlib, and Scikit-learn.

## 8. Repository Structure

```text
Customer-Churn-Prediction-ANN/
│
├── data/                       # Local dataset (not uploaded)
│   └── Churn_Modelling.csv
│
├── customer_churn_ann.ipynb    # Model implementation
├── customer_churn_ann.keras    # Trained ANN model
├── scaler.pkl                  # Saved feature scaler
├── requirements.txt            # Python dependencies
├── .gitignore                  # Ignored files
└── README.md                   # Project documentation
```

## 9. Installation and Usage

### Step 1: Clone the repository

```bash
git clone https://github.com/Ziyanawaz-56990/Customer-Churn-Prediction-ANN.git
```

### Step 2: Navigate into the project

```bash
cd Customer-Churn-Prediction-ANN
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Download the dataset

Download `Churn_Modelling.csv` from the Kaggle dataset linked above and place it inside the `data/` folder.

### Step 7: Run the notebook

Open `customer_churn_ann.ipynb` in Jupyter Notebook or VS Code and execute the cells.

## 10. Future Improvements

- Hyperparameter tuning
- Experimentation with different ANN architectures
- Model explainability
- Interactive customer churn prediction interface
- Further model optimisation

## 11. Author

**Ziya Nawaz**

B.Tech – Computer Science and Engineering  
International Institute of Information Technology, Bhubaneswar

---

*Developed as a machine learning learning project to explore Artificial Neural Networks and their application to binary classification.*
