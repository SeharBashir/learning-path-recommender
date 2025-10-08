import pandas as pd
from sklearn.decomposition import NMF
from sklearn.preprocessing import MinMaxScaler

def train_model(csv_path):
    df = pd.read_csv(csv_path)
    pivot = df.pivot_table(index='intern_id', columns='module_id', values='rating', fill_value=0)
    model = NMF(n_components=2, init='random', random_state=42)
    W = model.fit_transform(pivot)
    H = model.components_
    return model, pivot, W, H

def recommend_for_intern(intern_id, pivot, W, H):
    if intern_id not in pivot.index:
        return []

    intern_index = pivot.index.get_loc(intern_id)
    preds = W[intern_index, :] @ H
    scaler = MinMaxScaler((0, 5))
    preds_scaled = scaler.fit_transform(preds.reshape(-1, 1)).flatten()
    module_ids = pivot.columns
    recommendations = sorted(zip(module_ids, preds_scaled), key=lambda x: x[1], reverse=True)
    return recommendations[:3]
