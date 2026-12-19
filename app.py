
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="Ames Housing Price Prediction")

st.title("Ames Housing Price Prediction")
st.write("This project predicts home sale prices in Ames, Iowa, using housing data from 2006 to 2010.")

@st.cache_data
def load_data():
    url = "https://vincentarelbundock.github.io/Rdatasets/csv/openintro/ames.csv"
    return pd.read_csv(url, index_col=0)

df = load_data()

features = ["area", "Neighborhood", "Year.Built", "Overall.Qual"]

@st.cache_resource
def train_model(df):
    X = df[features]
    y = df["price"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), ["area", "Year.Built", "Overall.Qual"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["Neighborhood"])
    ])

    model = make_pipeline(
        preprocessor,
        RandomForestRegressor(n_estimators=100, random_state=42)
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    errors = np.abs(y_test.to_numpy() - predictions)

    mae = np.mean(errors)

    # Calibrate a 95% marginal prediction interval
    n = len(errors)
    k = min(n, int(np.ceil((n + 1) * 0.95)))
    error_bound = np.sort(errors)[k - 1]

    return model, mae, error_bound

model, mae, error_bound = train_model(df)

st.header("Enter Housing Characteristics")

area = st.number_input(
    "Living area (square feet)",
    min_value=int(df["area"].min()),
    max_value=int(df["area"].max()),
    value=1500,
    step=50
)

neighborhood = st.selectbox(
    "Neighborhood",
    sorted(df["Neighborhood"].unique())
)

year_built = st.slider(
    "Year built",
    int(df["Year.Built"].min()),
    int(df["Year.Built"].max()),
    1990
)

quality = st.slider(
    "Overall quality (1–10)", 1, 10, 6
)

input_data = pd.DataFrame({
    "area": [area],
    "Neighborhood": [neighborhood],
    "Year.Built": [year_built],
    "Overall.Qual": [quality]
})

prediction = model.predict(input_data)[0]

lower = max(0, prediction - error_bound)
upper = prediction + error_bound

st.header("Prediction Results")

st.metric("Predicted Sale Price", f"${prediction:,.0f}")

st.write(
    f"Estimated 95% prediction interval: "
    f"${lower:,.0f} to ${upper:,.0f}"
)

st.metric("Historical Test MAE", f"${mae:,.2f}")

# Interactive visualization
st.header("Prediction and Historical Sale Prices")

fig, ax = plt.subplots(figsize=(8, 4))

ax.hist(
    df["price"],
    bins=30,
    color="steelblue",
    edgecolor="white",
    alpha=0.7
)

ax.axvline(
    prediction,
    color="red",
    linewidth=2,
    label="Predicted price"
)

ax.axvspan(
    lower,
    upper,
    color="orange",
    alpha=0.25,
    label="Prediction interval"
)

ax.set_xlabel("Sale price (USD)")
ax.set_ylabel("Number of sales")
ax.set_title("Predicted Price and Historical Sale Prices")
ax.legend()

st.pyplot(fig)
plt.close(fig)

st.header("Limitations")

st.write(
    "This model is based on home sales from 2006 to 2010. "
    "It should be tested on more recent data before being used "
    "in the current housing market."
)

st.caption(
    "The prediction interval uses held-out prediction errors "
    "for calibration and assumes comparable housing data. "
    "Its coverage has not been independently validated."
)

st.caption("Data source: OpenIntro Ames Housing dataset.")
