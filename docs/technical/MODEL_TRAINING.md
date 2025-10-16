# Model Training

## Overview

The model training script uses scikit-learn to train a LogisticRegression model on synthetic classification data generated with `make_classification`.

## File: `app/train_model.py`

This script performs the following steps:

1. Generates synthetic dataset with 1000 samples and 4 features
2. Splits the dataset into training (80%) and testing (20%) sets
3. Trains a LogisticRegression model on the training data
4. Saves the trained model as `model.pkl`
5. Evaluates the model on the test set and prints accuracy

## Synthetic Data Generation

The synthetic data is generated using `sklearn.datasets.make_classification` with the following parameters:

- `n_samples=1000`: 1000 data samples
- `n_features=4`: 4 features per sample
- `n_classes=3`: 3 classification classes
- `n_redundant=0`: No redundant features
- `n_informative=4`: All features are informative
- `random_state=42`: Fixed random state for reproducibility

## Model Details

- **Algorithm**: LogisticRegression
- **Parameters**: 
  - `random_state=42`: Fixed random state for reproducibility
  - `max_iter=1000`: Maximum iterations for convergence

## Usage

To train the model, run:

```bash
cd app
python train_model.py
```

This will generate a new `model.pkl` file in the `app/` directory.

## Output

The script will output:
- Confirmation that the model was trained and saved
- Model accuracy on the test set
- Sample prediction probabilities