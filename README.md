# 🛒 E-Commerce Product Recommendation & Customer Analytics Dashboard

## 📌 Project Overview

This project builds an **end-to-end E-Commerce Recommendation System and Analytics Dashboard** using transactional retail data.

The system recommends products frequently purchased together using **Item-Based Collaborative Filtering with Cosine Similarity** and provides an **interactive analytics dashboard** for exploring customer behavior, sales trends, and customer segments.

The dashboard is built with **Streamlit** and interactive visualizations using **Plotly**.

---

## 🚀 Key Features

### 🔍 Product Recommendation Engine

* Item-based collaborative filtering
* Cosine similarity between products
* Top recommended products with similarity scores
* Explainable recommendations (reason for recommendation)

### 🧠 Product Similarity Visualization

* 2D Product Similarity Map using **PCA**
* Visual representation of product relationships

### 👤 Customer Insights

* Customer purchase behavior visualization
* Top products purchased by individual customers

### 🧩 Customer Segmentation

* **RFM Analysis (Recency, Frequency, Monetary)**
* Customer clustering using **K-Means**
* Interactive customer segmentation visualization
* Segment distribution and summary statistics

### 📊 Sales Analytics

* Business KPI metrics
* Top selling products
* Revenue by country
* Monthly revenue trends

### 🎛 Interactive Dashboard

* Sidebar filters (Country, Year)
* Tab-based layout
* Interactive charts with hover and zoom

---

## 🧠 Machine Learning Methods

### 1️⃣ Item-Based Collaborative Filtering

Steps used in the recommendation system:

1. Create a **Product–Customer Matrix**
2. Compute **Cosine Similarity** between products
3. Identify similar products
4. Recommend the top N similar items

### 2️⃣ Customer Segmentation (Unsupervised Learning)

Customers are segmented using **RFM analysis**:

| Metric    | Description              |
| --------- | ------------------------ |
| Recency   | Days since last purchase |
| Frequency | Number of purchases      |
| Monetary  | Total spending           |

Clustering is performed using **K-Means**.

---

## 📊 Dashboard Sections

### 1️⃣ Recommendation Engine

* Select a product
* View recommended products
* Similarity score visualization
* Product similarity map

### 2️⃣ Customer Insights

* Analyze customer purchase behavior
* Identify frequently purchased items

### 3️⃣ Customer Segmentation

* RFM clustering visualization
* Segment distribution
* Segment characteristics

### 4️⃣ Sales Analytics

* Business KPI metrics
* Top selling products
* Revenue by country
* Monthly revenue trends

---

## 🏗 Project Structure

```
product-recommendation-system
│
├── app
│   └── app.py                # Streamlit dashboard
│
├── data
│   └── online_retail.xlsx   # Dataset
│
├── scripts
│   └── build_model.py       # Model training script
│
├── notebooks
│   └── recommendation_system.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Plotly
* Matplotlib

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/kishanpatel7538/product-recommendation-system.git
```

Navigate to the project folder:

```
cd product-recommendation-system
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ Run the Dashboard

Run the Streamlit app:

```
streamlit run app/app.py
```

The dashboard will open in your browser.

---

## 📦 Build Recommendation Model

The trained model file is not included due to GitHub file size limits.

To generate the recommendation model run:

```
python scripts/build_model.py
```

---

## 📈 Future Improvements

* Hybrid recommendation system
* Recommendation network visualization
* Customer lifetime value prediction
* Online deployment of the dashboard

---

## 👨‍💻 Author

**Kishan Patel**

Data Science Portfolio Project demonstrating:

* Recommendation systems
* Customer segmentation
* Machine learning workflows
* Interactive analytics dashboards
