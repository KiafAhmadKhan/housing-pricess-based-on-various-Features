<div align="center">
  <h1>🏠 Housing Price Predictor (Gradient Boosting Regressor)</h1>
  <p>A supervised Machine Learning regression model built with <b>Scikit-Learn</b> using <b>Gradient Boosting</b> to forecast house prices based on square footage, bedrooms, bathrooms, and location.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Algorithm-Gradient_Boosting-10B981?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

Build a predictive regression model using **Gradient Boosting** to estimate housing prices based on key property features:
- **Square Footage**
- **Number of Bedrooms**
- **Number of Bathrooms**
- **Location** (`rural`, `city`, `urban`)

---

## ⚙️ How It Works

1. **Data Preparation & One-Hot Encoding:** Loads property records into a Pandas DataFrame and converts the categorical `Location` column into numerical dummy variables (`Location_city`, `Location_rural`, `Location_urban`) using `pd.get_dummies`.
2. **Train-Test Split:** Splits the dataset into 80% training and 20% testing sets (`random_state=42`).
3. **Model Training & Evaluation:** Trains a `GradientBoostingRegressor` and evaluates prediction error using **Mean Squared Error (MSE)**.
4. **Interactive Price Prediction:** Takes custom house details from the user via terminal input, encodes the location, and outputs the predicted house price.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `pandas`, `scikit-learn` (`GradientBoostingRegressor`, `train_test_split`, `mean_squared_error`)

---

## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/housing-pricess-based-on-various-Features.git](https://github.com/KiafAhmadKhan/housing-pricess-based-on-various-Features.git)
cd housing-pricess-based-on-various-Features
pip install pandas scikit-learn
python main.py

(Replace main.py with your actual .py filename.)

Example Input
Plaintext
Enter the Detils for house prediction:
Square footage: 1800
NO. of bedroom: 3
No. of bathroom: 2.5
location rural/city/urban (0/1/2): city
👨‍💻 Author
Kaif Ahmad Khan


