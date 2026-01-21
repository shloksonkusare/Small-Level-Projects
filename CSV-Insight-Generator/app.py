import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="CSV Insight Generator",
    layout="wide"
)

# -----------------------------
# Title & Description
# -----------------------------
st.title("📊 CSV Insight Generator")
st.write(
    "Upload a CSV file to automatically analyze data quality, visualize patterns, "
    "detect outliers, and generate insights."
)

# -----------------------------
# File Upload
# -----------------------------
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file:
    try:
        # -----------------------------
        # Load CSV
        # -----------------------------
        df = pd.read_csv(uploaded_file)

        # -----------------------------
        # Identify Numeric Columns (DEFINE EARLY)
        # -----------------------------
        numeric_cols = df.select_dtypes(include=np.number).columns

        # -----------------------------
        # Dataset Preview
        # -----------------------------
        st.subheader("🔍 Dataset Preview")
        st.dataframe(df.head())

        # -----------------------------
        # Dataset Shape
        # -----------------------------
        st.subheader("📐 Dataset Shape")
        st.write(f"Rows: **{df.shape[0]}**, Columns: **{df.shape[1]}**")

        # -----------------------------
        # Column Types
        # -----------------------------
        st.subheader("📁 Column Types")
        col_info = pd.DataFrame({
            "Column Name": df.columns,
            "Data Type": df.dtypes.astype(str)
        })
        st.dataframe(col_info)

        # -----------------------------
        # Summary Statistics
        # -----------------------------
        st.subheader("📊 Summary Statistics")
        st.dataframe(df.describe(include="all"))

        # -----------------------------
        # Correlation Heatmap
        # -----------------------------
        st.subheader("🔗 Correlation Heatmap")

        if len(numeric_cols) >= 2:
            corr = df[numeric_cols].corr()

            fig = px.imshow(
                corr,
                text_auto=True,
                aspect="auto",
                title="Correlation Between Numeric Features"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Need at least 2 numeric columns for correlation analysis.")

        # -----------------------------
        # Missing Values Analysis
        # -----------------------------
        st.subheader("❌ Missing Values Report")

        missing = df.isnull().sum()
        missing = missing[missing > 0]

        if missing.empty:
            st.success("✅ No missing values found.")
        else:
            st.dataframe(missing.to_frame(name="Missing Count"))

            # Missing values visualization
            st.subheader("❌ Missing Values Visualization")
            missing_df = missing.reset_index()
            missing_df.columns = ["Column", "Missing Count"]

            fig = px.bar(
                missing_df,
                x="Column",
                y="Missing Count",
                title="Missing Values per Column"
            )
            st.plotly_chart(fig, use_container_width=True)

        # -----------------------------
        # Numeric Column Distribution
        # -----------------------------
        st.subheader("📈 Numeric Column Distribution")

        if len(numeric_cols) > 0:
            selected_col = st.selectbox(
                "Select a numeric column",
                numeric_cols
            )

            fig = px.histogram(
                df,
                x=selected_col,
                nbins=30,
                title=f"Distribution of {selected_col}"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No numeric columns available.")

        # -----------------------------
        # Outlier Detection (IQR Method)
        # -----------------------------
        st.subheader("🚨 Outlier Detection (IQR Method)")

        outlier_report = {}

        if len(numeric_cols) == 0:
            st.warning("⚠️ No numeric columns available for outlier detection.")
        else:
            for col in numeric_cols:
                Q1 = df[col].quantile(0.25)
                Q3 = df[col].quantile(0.75)
                IQR = Q3 - Q1

                lower = Q1 - 1.5 * IQR
                upper = Q3 + 1.5 * IQR

                outliers = df[(df[col] < lower) | (df[col] > upper)]
                outlier_report[col] = outliers.shape[0]

            outlier_df = pd.DataFrame.from_dict(
                outlier_report,
                orient="index",
                columns=["Outlier Count"]
            )

            st.dataframe(outlier_df)

            # Outlier visualization
            st.subheader("🚨 Outliers per Column")
            outlier_df_plot = outlier_df.reset_index()
            outlier_df_plot.columns = ["Column", "Outlier Count"]

            fig = px.bar(
                outlier_df_plot,
                x="Column",
                y="Outlier Count",
                title="Outlier Count per Numeric Column"
            )
            st.plotly_chart(fig, use_container_width=True)

        # -----------------------------
        # Auto Insight Generator
        # -----------------------------
        st.subheader("🧠 Auto-Generated Insights")

        insights = []

        # Insight 1 — Missing values
        if not missing.empty:
            col = missing.idxmax()
            insights.append(
                f"Column **{col}** has the highest missing values "
                f"(**{missing[col]}**). Consider cleaning or imputing it."
            )

        # Insight 2 — Highest variability
        if len(numeric_cols) > 0:
            stds = df[numeric_cols].std()
            var_col = stds.idxmax()
            insights.append(
                f"Column **{var_col}** shows the highest variability "
                f"(std = **{stds[var_col]:.2f}**), indicating potential anomalies."
            )

        # Insight 3 — Most outliers
        if outlier_report:
            max_outlier_col = max(outlier_report, key=outlier_report.get)
            if outlier_report[max_outlier_col] > 0:
                insights.append(
                    f"Column **{max_outlier_col}** contains the most outliers "
                    f"(**{outlier_report[max_outlier_col]}**), which may impact analysis."
                )

        # Insight 4 — Highest mean
        if len(numeric_cols) > 0:
            means = df[numeric_cols].mean()
            top_mean_col = means.idxmax()
            insights.append(
                f"Column **{top_mean_col}** has the highest average value "
                f"(mean = **{means[top_mean_col]:.2f}**)."
            )

        # Insight 5 — Duplicate rows
        dup_count = df.duplicated().sum()
        if dup_count > 0:
            insights.append(
                f"The dataset contains **{dup_count} duplicate rows**, "
                f"which could be removed to improve data quality."
            )

        # Display insights
        if insights:
            for i, insight in enumerate(insights, 1):
                st.markdown(f"**Insight {i}:** {insight}")
        else:
            st.info("No strong patterns detected. Dataset looks clean!")

        # -----------------------------
        # Download Summary Report
        # -----------------------------
        st.subheader("📥 Download Summary Report")

        report_text = "\n".join([f"- {insight}" for insight in insights])

        st.download_button(
            label="Download Insights Report",
            data=report_text,
            file_name="insights_report.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"❌ Error reading file: {e}")

else:
    st.info("👆 Upload a CSV file to begin.")
