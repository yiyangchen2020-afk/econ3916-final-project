
# Ames Housing Price Prediction

## Project Overview

This project predicts home sale prices in Ames, Iowa, using living area, neighborhood, year built, and overall quality. The results can help real estate agents estimate home sale prices.

## Data Source

The OpenIntro Ames Housing dataset contains 2,930 home sales from 2006 to 2010.

https://www.openintro.org/data/index.php?data=ames

## Methods

- Exploratory Data Analysis (EDA)
- 80/20 train/test split
- Ridge Regression
- Random Forest
- 5-fold Cross-Validation
- Permutation Feature Importance

## Results

| Metric | Ridge Regression | Random Forest |
|---|---:|---:|
| Test MAE ($) | 24,279.03 | 20,850.37 |
| Test RMSE ($) | 38,696.00 | 31,894.58 |
| Test R² | 0.8132 | 0.8731 |
| CV Mean MAE ($) | 23,128.01 | 21,050.89 |
| CV SD MAE ($) | 1,395.52 | 1,862.17 |

Random forest reduces test MAE by 14.1% compared with Ridge regression. Overall quality and living area are the two most important predictors. These results do not imply causation.

## How to Run

Open Final_Project.ipynb in Google Colab and run all cells. The dataset is downloaded directly in the notebook.

## Limitations

The data are from 2006 to 2010. The model should be tested on more recent housing data before being used in the current market.

## Streamlit App

https://yiyang-ames-housing.streamlit.app/

### How to Use the Dashboard

Users can adjust four housing characteristics:

- Living area (square feet)
- Neighborhood
- Year built
- Overall quality (1–10)

The Random Forest model provides a predicted sale price and an estimated 95% prediction interval. The visualization updates automatically when users change the input values.

The prediction interval is calibrated using held-out prediction errors. Its coverage has not been independently validated.

### Run the Dashboard Locally

Clone the repository:

```bash
git clone https://github.com/yiyangchen2020-afk/econ3916-final-project.git
cd econ3916-final-project
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## Video Presentation

[ECON 3916 Final Project - Ames Housing Price Prediction](https://youtu.be/3dW5AFTygRo)

