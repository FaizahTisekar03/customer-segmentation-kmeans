import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


# =====================================================
# PAGE SETTINGS
# =====================================================

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="👥",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #f8fafc;
}

/* Main title */
.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #111827;
    margin-bottom: 0;
}

.subtitle {
    font-size: 17px;
    color: #6b7280;
    margin-top: 5px;
    margin-bottom: 30px;
}

/* Cards */
.card {
    background-color: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.05);
}

/* Metric */
.metric-label {
    font-size: 14px;
    color: #6b7280;
}

.metric-number {
    font-size: 28px;
    font-weight: 700;
    color: #111827;
}

/* Section */
.section {
    font-size: 25px;
    font-weight: 700;
    color: #111827;
    margin-top: 30px;
    margin-bottom: 15px;
}

/* Prediction */
.prediction {
    background-color: #f0f9ff;
    border-radius: 14px;
    padding: 20px;
    margin-top: 20px;
    border: 1px solid #bae6fd;
}

.prediction-title {
    font-size: 13px;
    color: #0369a1;
    font-weight: 600;
}

.prediction-value {
    font-size: 32px;
    font-weight: 800;
    color: #111827;
}

/* Footer */
.footer {
    text-align: center;
    color: #9ca3af;
    padding: 30px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv("mall_customers.csv")


# =====================================================
# SELECT FEATURES
# =====================================================

X = df[
    [
        "Annual Income (k$)",
        "Spending Score (1-100)"
    ]
]


# =====================================================
# STANDARDIZE DATA
# =====================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)


# =====================================================
# K-MEANS
# =====================================================

kmeans = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X_scaled)

df["Cluster"] = clusters


# =====================================================
# CLUSTER CENTRES
# =====================================================

centers = scaler.inverse_transform(
    kmeans.cluster_centers_
)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div class="main-title">👥 Customer Segmentation</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover customer groups using K-Means clustering'
    '</div>',
    unsafe_allow_html=True
)


# =====================================================
# DASHBOARD METRICS
# =====================================================

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">Total Customers</div>
        <div class="metric-number">{len(df)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">Features</div>
        <div class="metric-number">2</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col3:

    st.markdown(
        """
        <div class="card">
        <div class="metric-label">Clusters</div>
        <div class="metric-number">5</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col4:

    st.markdown(
        """
        <div class="card">
        <div class="metric-label">Algorithm</div>
        <div class="metric-number">K-Means</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# CUSTOMER PREDICTION
# =====================================================

st.markdown(
    '<div class="section">🎯 Find Your Customer Segment</div>',
    unsafe_allow_html=True
)


left, right = st.columns([0.8, 1.2])


# =====================================================
# INPUT PANEL
# =====================================================

with left:

    st.markdown(
        '<div class="card">',
        unsafe_allow_html=True
    )

    st.markdown("### Customer Details")

    st.write(
        "Enter the customer's information below."
    )

    income = st.slider(
        "Annual Income (k$)",
        min_value=0,
        max_value=150,
        value=50
    )

    spending = st.slider(
        "Spending Score",
        min_value=1,
        max_value=100,
        value=50
    )

    st.write("")

    predict = st.button(
        "🔍 Analyze Customer",
        use_container_width=True
    )

    if predict:

        new_customer = [[
            income,
            spending
        ]]

        new_customer_scaled = scaler.transform(
            new_customer
        )

        prediction = kmeans.predict(
            new_customer_scaled
        )[0]

        center_income = centers[prediction][0]
        center_spending = centers[prediction][1]

        st.markdown(
            f"""
            <div class="prediction">

            <div class="prediction-title">
            CUSTOMER SEGMENT
            </div>

            <div class="prediction-value">
            Cluster {prediction}
            </div>

            <br>

            Annual Income: <b>{income} k$</b><br>
            Spending Score: <b>{spending}</b>

            <br><br>

            Cluster Centre:<br>
            Income: <b>{center_income:.2f} k$</b><br>
            Spending Score: <b>{center_spending:.2f}</b>

            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )


# =====================================================
# LIVE VISUALIZATION
# =====================================================

with right:

    st.markdown(
        '<div class="card">',
        unsafe_allow_html=True
    )

    st.markdown("### 📊 Customer Distribution")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.scatter(
        df["Annual Income (k$)"],
        df["Spending Score (1-100)"],
        c=df["Cluster"],
        cmap="rainbow",
        s=70,
        alpha=0.8
    )

    ax.scatter(
        centers[:, 0],
        centers[:, 1],
        c="black",
        marker="X",
        s=250,
        label="Centroids"
    )

    ax.set_xlabel("Annual Income (k$)")
    ax.set_ylabel("Spending Score (1-100)")
    ax.set_title("Customer Segments")

    ax.legend()

    ax.grid(alpha=0.2)

    st.pyplot(fig)

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )


# =====================================================
# CLUSTER SUMMARY
# =====================================================

st.markdown(
    '<div class="section">⭐ Cluster Summary</div>',
    unsafe_allow_html=True
)


summary = []

for i, center in enumerate(centers):

    cluster_customers = df[
        df["Cluster"] == i
    ]

    summary.append({

        "Cluster":
            f"Cluster {i}",

        "Customers":
            len(cluster_customers),

        "Average Income":
            f"{center[0]:.2f} k$",

        "Average Spending":
            f"{center[1]:.2f}"
    })


summary_df = pd.DataFrame(summary)


st.dataframe(
    summary_df,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# ELBOW METHOD
# =====================================================

st.markdown(
    '<div class="section">📉 Choosing the Number of Clusters</div>',
    unsafe_allow_html=True
)


wcss = []


for i in range(1, 11):

    model = KMeans(
        n_clusters=i,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)

    wcss.append(model.inertia_)


fig2, ax2 = plt.subplots(figsize=(10, 5))

ax2.plot(
    range(1, 11),
    wcss,
    marker="o"
)

ax2.set_xlabel("Number of Clusters (K)")
ax2.set_ylabel("WCSS")
ax2.set_title("Elbow Method")

ax2.grid(alpha=0.2)

st.pyplot(fig2)


# =====================================================
# DATASET
# =====================================================

st.markdown(
    '<div class="section">📋 Customer Dataset</div>',
    unsafe_allow_html=True
)


st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# DOWNLOAD
# =====================================================

csv = df.to_csv(index=False)


st.download_button(
    "⬇️ Download Clustered Dataset",
    csv,
    "customer_segments.csv",
    "text/csv",
    use_container_width=True
)


# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
    <div class="footer">
    Customer Segmentation • K-Means Clustering
    </div>
    """,
    unsafe_allow_html=True
)