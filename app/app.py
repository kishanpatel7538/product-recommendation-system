import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

st.set_page_config(
    page_title="E-Commerce Recommendation Dashboard",
    layout="wide"
)

st.title("🛒 E-Commerce Recommendation & Analytics Dashboard")

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_excel(
        "data\online_retail.xlsx"
    )

    df.columns = df.columns.str.replace(" ", "")

    df = df.dropna(subset=["CustomerID"])
    df = df[df["Quantity"] > 0]

    df["Revenue"] = df["Quantity"] * df["Price"]

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["Year"] = df["InvoiceDate"].dt.year

    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    return df


df = load_data()

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.header("Dashboard Filters")

country_filter = st.sidebar.multiselect(
    "Country",
    df["Country"].unique(),
    default=df["Country"].unique()
)

year_filter = st.sidebar.multiselect(
    "Year",
    df["Year"].unique(),
    default=df["Year"].unique()
)

df = df[(df["Country"].isin(country_filter)) & (df["Year"].isin(year_filter))]

# =====================================================
# LOAD RECOMMENDATION MODEL
# =====================================================

@st.cache_resource
def load_model():

    similarity_df = pickle.load(open(
        r"C:\Users\Administrator\product-recommendation-system\models\similarity_model.pkl",
        "rb"
    ))

    return similarity_df


similarity_df = load_model()

# =====================================================
# CREATE TABS
# =====================================================

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "🔍 Recommendation Engine",
        "👤 Customer Insights",
        "🧩 Customer Segmentation",
        "📊 Sales Analytics"
    ]
)

# =====================================================
# TAB 1 - RECOMMENDATION ENGINE
# =====================================================

with tab1:

    st.header("Product Recommendation")

    product = st.selectbox(
        "Select Product",
        similarity_df.index
    )

    def recommend_products(product, n=5):

        similar_products = similarity_df[product].sort_values(ascending=False)

        recommendations = similar_products.iloc[1:n+1]

        return recommendations


    if st.button("Recommend Products"):

        recs = recommend_products(product)

        st.subheader("📦 Recommended Products")

        for product_name, score in recs.items():

            st.markdown(f"### 🛍️ {product_name}")

            st.write(f"Similarity Score: {round(score,2)}")

            st.write(
                "Reason: Customers frequently purchase this product together with the selected item."
            )

            st.markdown("---")

        fig = px.bar(
            recs,
            orientation="h",
            title="Product Similarity Scores"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -------------------------
    # Product Similarity Map
    # -------------------------

    st.subheader("Product Similarity Map")

    product_matrix = df.pivot_table(
        index="Description",
        columns="CustomerID",
        values="Quantity",
        fill_value=0
    )

    pca = PCA(n_components=2)

    coords = pca.fit_transform(product_matrix)

    pca_df = pd.DataFrame(
        coords,
        columns=["x","y"],
        index=product_matrix.index
    )

    fig2 = px.scatter(
        pca_df,
        x="x",
        y="y",
        title="Product Similarity Map"
    )

    st.plotly_chart(fig2, use_container_width=True)

# =====================================================
# TAB 2 - CUSTOMER INSIGHTS
# =====================================================

with tab2:

    st.header("Customer Purchase Behavior")

    customer_id = st.selectbox(
        "Select Customer",
        df["CustomerID"].unique()
    )

    customer_data = df[df["CustomerID"] == customer_id]

    customer_products = customer_data["Description"].value_counts().head(10)

    fig3 = px.bar(
        customer_products,
        title="Customer Purchase Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

# =====================================================
# TAB 3 - CUSTOMER SEGMENTATION
# =====================================================

with tab3:

    st.header("Customer Segmentation (RFM Analysis)")

    # -------------------------
    # RFM Calculation
    # -------------------------

    rfm = df.groupby("CustomerID").agg({
        "InvoiceDate": "max",
        "Invoice": "count",
        "Revenue": "sum"
    })

    rfm.columns = ["Recency", "Frequency", "Monetary"]

    rfm["Recency"] = (df["InvoiceDate"].max() - rfm["Recency"]).dt.days

    # -------------------------
    # Scale Data
    # -------------------------

    scaler = StandardScaler()

    rfm_scaled = scaler.fit_transform(rfm)

    # -------------------------
    # KMeans Clustering
    # -------------------------

    kmeans = KMeans(n_clusters=4, random_state=42)

    rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

    # -------------------------
    # Cluster Visualization
    # -------------------------

    fig = px.scatter(
        rfm,
        x="Recency",
        y="Monetary",
        color=rfm["Cluster"].astype(str),
        title="Customer Segments (RFM Clustering)"
    )

    st.plotly_chart(fig, use_container_width=True)

    # -------------------------
    # Cluster Distribution
    # -------------------------

    st.subheader("Customer Distribution by Segment")

    cluster_counts = rfm["Cluster"].value_counts()

    fig2 = px.bar(
        cluster_counts,
        title="Number of Customers in Each Segment"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # -------------------------
    # Cluster Summary
    # -------------------------

    st.subheader("Segment Characteristics")

    summary = rfm.groupby("Cluster").mean().round(2)

    st.dataframe(summary)

# =====================================================
# TAB 4 - SALES ANALYTICS
# =====================================================

with tab4:

    st.header("Business Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"${df['Revenue'].sum():,.0f}")
    col2.metric("Total Customers", df["CustomerID"].nunique())
    col3.metric("Total Orders", df["Invoice"].nunique())

    # -------------------------
    # Top Products
    # -------------------------

    st.subheader("Top Selling Products")

    top_products = df["Description"].value_counts().head(10)

    fig4 = px.bar(
        top_products,
        title="Top Selling Products"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # -------------------------
    # Revenue by Country
    # -------------------------

    st.subheader("Revenue by Country")

    country_sales = df.groupby("Country")["Revenue"].sum().sort_values(
        ascending=False
    ).head(10)

    fig5 = px.bar(
        country_sales,
        title="Top Revenue Countries"
    )

    st.plotly_chart(fig5, use_container_width=True)

    # -------------------------
    # Monthly Revenue Trend
    # -------------------------

    st.subheader("Monthly Revenue Trend")

    monthly_sales = df.groupby("Month")["Revenue"].sum().reset_index()

    monthly_sales = monthly_sales.sort_values("Month")

    fig6 = px.line(
        monthly_sales,
        x="Month",
        y="Revenue",
        title="Monthly Revenue Trend"
    )

    st.plotly_chart(fig6, use_container_width=True)