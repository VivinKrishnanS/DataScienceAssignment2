
import streamlit as st
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, r2_score, mean_squared_error

st.set_page_config(
    page_title="Student Salary Prediction",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Student Salary Increment Prediction")
st.write("Machine Learning Application using Random Forest")

st.sidebar.header("Project Information")
st.sidebar.info(
    "This application predicts the selected target "
    "using a machine learning model."
)

uploaded_file = st.file_uploader(
    "Upload your dataset (CSV)",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)

    st.write("Dataset Shape:", df.shape)

    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Rows", df.shape[0])

    with col2:
        st.metric("Total Columns", df.shape[1])

    st.subheader("Select Prediction Target")

    target = st.selectbox(
        "Choose the column to predict",
        df.columns
    )

    if st.button("Train Model"):

        data = df.dropna(subset=[target]).copy()

        X = data.drop(columns=[target])
        y = data[target]

        if y.nunique() < 2:
            st.error("Target must contain at least two unique values.")
            st.stop()

        if len(data) < 5:
            st.error("Dataset is too small for model training.")
            st.stop()

        numeric_features = X.select_dtypes(
            include=np.number
        ).columns.tolist()

        categorical_features = X.select_dtypes(
            exclude=np.number
        ).columns.tolist()

        numeric_transformer = Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])

        categorical_transformer = Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ])

        transformers = []

        if numeric_features:
            transformers.append(
                ("numeric", numeric_transformer, numeric_features)
            )

        if categorical_features:
            transformers.append(
                ("categorical", categorical_transformer,
                 categorical_features)
            )

        if not transformers:
            st.error("No usable input features found.")
            st.stop()

        preprocessor = ColumnTransformer(
            transformers=transformers
        )

        is_classification = (
            y.dtype == "object"
            or y.dtype == "bool"
            or y.nunique() <= 10
        )

        if is_classification:
            model = RandomForestClassifier(
                n_estimators=100,
                random_state=42
            )
        else:
            model = RandomForestRegressor(
                n_estimators=100,
                random_state=42
            )

        pipeline = Pipeline(steps=[
            ("preprocessor", preprocessor),
            ("model", model)
        ])

        stratify = None

        if is_classification and y.value_counts().min() >= 2:
            stratify = y

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=stratify
        )

        with st.spinner("Training machine learning model..."):
            pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_test)

        st.success("Model trained successfully!")

        st.subheader("Model Evaluation")

        if is_classification:
            score = accuracy_score(y_test, predictions)
            st.metric("Accuracy", f"{score:.2%}")
        else:
            r2 = r2_score(y_test, predictions)
            mse = mean_squared_error(y_test, predictions)

            col1, col2 = st.columns(2)

            col1.metric("R² Score", f"{r2:.3f}")
            col2.metric("Mean Squared Error", f"{mse:.3f}")

        st.subheader("Prediction Results")

        results = pd.DataFrame({
            "Actual": y_test.values,
            "Predicted": predictions
        })

        st.dataframe(results, use_container_width=True)

        st.subheader("Make a New Prediction")

        st.write("Enter values for a new student:")

        input_values = {}

        for column in X.columns:

            if column in numeric_features:
                input_values[column] = st.number_input(
                    f"{column}",
                    value=float(X[column].median())
                )

            else:
                options = X[column].dropna().unique().tolist()

                if options:
                    input_values[column] = st.selectbox(
                        f"{column}",
                        options
                    )
                else:
                    input_values[column] = ""

        if st.button("Predict Student Result"):

            new_data = pd.DataFrame([input_values])

            result = pipeline.predict(new_data)[0]

            st.success(f"Predicted Result: {result}")

else:
    st.info("Please upload your CSV dataset to get started.")

    st.write(
        "The application will display the dataset, "
        "train a machine learning model, evaluate it "
        "and generate predictions."
    )
