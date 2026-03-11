import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import pickle

print("Loading dataset...")

df = pd.read_excel(
    r"C:\Users\Administrator\product-recommendation-system\data\online_retail.xlsx"
)

df.columns = df.columns.str.replace(" ", "")

df = df.dropna(subset=["CustomerID"])
df = df[df["Quantity"] > 0]

print("Building product matrix...")

product_matrix = df.pivot_table(
    index="Description",
    columns="CustomerID",
    values="Quantity",
    fill_value=0
)

print("Computing similarity matrix...")

similarity = cosine_similarity(product_matrix)

similarity_df = pd.DataFrame(
    similarity,
    index=product_matrix.index,
    columns=product_matrix.index
)

print("Saving model...")

pickle.dump(similarity_df, open(
    r"C:\Users\Administrator\product-recommendation-system\models\similarity_model.pkl", "wb"
))

print("Model saved successfully")