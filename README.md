# Forecasting Case Study

This project builds a state-wise weekly forecasting pipeline using time-series preprocessing, feature engineering, and model comparison. It evaluates XGBoost, Prophet, and SARIMA models, selects the best-performing model for each state, and generates 8-week future forecasts. 

## Project Overview

The dataset contains historical records with the columns `State`, `Date`, `Total`, and `Category`. The workflow cleans the raw data, converts totals into numeric format, parses dates, resamples data into weekly frequency, creates time-series features, compares forecasting models, and produces future predictions for each state.

The main goal of this project is to identify the most suitable forecasting model for each state instead of using one single model for all states. This improves forecasting quality because different states may show different trends, seasonality, and variation patterns.

## Problem Statement

The objective is to forecast weekly `Total` values for each state using historical beverage-related data. The solution must:

- preprocess and clean the dataset,
- handle missing or invalid values,
- engineer forecasting features,
- compare multiple forecasting models,
- select the best model state-wise,
- generate 8-week future forecasts.

## Dataset Information

The dataset used in this project contains the following columns:

- `State` — state name
- `Date` — date of observation
- `Total` — target value to forecast
- `Category` — product category

During preprocessing, the notebook identifies that the dataset contains a single category: `Beverages`.

## Preprocessing Steps

The preprocessing workflow includes:

1. Loading the dataset from CSV.
2. Removing extra spaces from column names.
3. Converting the `Total` column from comma-separated strings to numeric values.
4. Parsing the `Date` column into datetime format.
5. Sorting the dataset by `State` and `Date`.
6. Resampling the data into weekly frequency.
7. Treating zero values as missing where necessary.
8. Applying forward fill and backward fill for missing weekly values within each state.

This ensures that the dataset is consistent and ready for time-series forecasting.

## Feature Engineering

After preprocessing, the project creates several forecasting features:

### Lag Features
- `lag_1`
- `lag_7`
- `lag_30`

These capture previous observations and help the model learn temporal dependencies.

### Rolling Features
- `rolling_mean_4`
- `rolling_std_4`

These represent recent trend and variability using a rolling window.

### Calendar Features
- `month`
- `weekofyear`
- `dayofweek`

These help the model capture calendar-based seasonal patterns.

## Train-Validation Split

The processed dataset is split into:

- training data
- validation data

An 8-week validation window is used. The last 8 weeks of the dataset are reserved for validation, while the earlier records are used for training. This setup helps evaluate model performance on unseen future data.

## Models Used

### 1. XGBoost
XGBoost is used as a machine learning regression model with lag, rolling, and calendar features. It is well-suited for structured tabular forecasting problems and can capture nonlinear relationships.

### 2. Prophet
Prophet is used for time-series forecasting with trend and seasonality modeling. It is applied individually for each state.

### 3. SARIMA
SARIMA is used as a classical statistical forecasting method. It models autoregression, differencing, moving averages, and seasonality.

## Evaluation Metrics

The models are evaluated using:

- **MAE (Mean Absolute Error)**
- **RMSE (Root Mean Squared Error)**

These metrics are used to compare model performance on validation data. The best model for each state is selected based on forecasting accuracy.

## Modeling Workflow

The complete workflow is:

1. Preprocess the raw dataset.
2. Create weekly state-wise time-series data.
3. Engineer lag, rolling, and calendar features.
4. Split data into train and validation sets.
5. Train XGBoost, Prophet, and SARIMA models.
6. Evaluate each model using MAE and RMSE.
7. Compare model performance for every state.
8. Select the best model for each state.
9. Train the final selected model.
10. Generate 8-week forecasts for each state.
11. Export the results as CSV files.

## Files in the Project

### Main Files

- `abc.ipynb`  
  Main notebook containing preprocessing, feature engineering, model training, evaluation, and forecasting.

- `Forecasting-Case-Study.xlsx-Sheet1.csv`  
  Input dataset used in the project.

- `app.py`  
  Python script version used for execution or deployment logic.

### Output Files

- `best_model_summary.csv`  
  Summary of the best selected model for each state along with evaluation metrics.

- `best_model_per_state.csv`  
  State-wise best model selection results.

- `model_comparison_by_state.csv`  
  Model performance comparison across states.

- `state_model_comparison_full.csv`  
  Full comparison table for all candidate models and all states.

- `state_8_week_forecasts.csv`  
  Final 8-week forecast results for each state.

- `preprocessing_summary.csv`  
  Summary of preprocessing and cleaning steps.

## Expected Output

The final output of this project is a state-wise 8-week forecast table. Each state gets future weekly predictions generated using its best-performing model.

The project also provides comparison reports showing which model performed best for each state and how the models differed in terms of MAE and RMSE.

## How to Run the Project

### Option 1: Run the Notebook
1. Open `abc.ipynb` in Jupyter Notebook or VS Code.
2. Run the cells in sequence from top to bottom.
3. Check the generated CSV files after execution.

### Option 2: Run the Python Script
If the script version is configured for execution:

```bash
python app.py
```

## Python Libraries Used

The project uses the following libraries:

- pandas
- numpy
- xgboost
- prophet
- statsmodels
- scikit-learn

Depending on your environment, you may install them using:

```bash
pip install pandas numpy xgboost prophet statsmodels scikit-learn
```

## Key Learning Outcomes

This project demonstrates:

- time-series data cleaning,
- weekly aggregation and missing-value handling,
- feature engineering for forecasting,
- machine learning vs statistical model comparison,
- state-wise model selection,
- future forecast generation.

## Conclusion

This forecasting case study presents a complete end-to-end time-series forecasting workflow. Instead of relying on one universal model, it compares multiple approaches and selects the best model for each state, making the final forecasting system more flexible and accurate.

