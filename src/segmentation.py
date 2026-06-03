import os
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def load_data(csv_path: str) -> pd.DataFrame:
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f'Dataset not found: {csv_path}')
    return pd.read_csv(csv_path)


def preprocess_features(df: pd.DataFrame) -> pd.DataFrame:
    features = ['Annual Income (k$)', 'Spending Score (1-100)']
    return df[features]


def scale_features(X: pd.DataFrame) -> pd.DataFrame:
    scaler = StandardScaler()
    return scaler.fit_transform(X)


def fit_kmeans(X_scaled: pd.DataFrame, n_clusters: int = 5, random_state: int = 42) -> KMeans:
    kmeans = KMeans(n_clusters=n_clusters, random_state=random_state)
    kmeans.fit(X_scaled)
    return kmeans


def add_cluster_labels(df: pd.DataFrame, labels) -> pd.DataFrame:
    df = df.copy()
    df['Cluster'] = labels
    return df


def save_clustered_data(df: pd.DataFrame, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def run_pipeline(
    input_path: str = '../data/Mall_Customers.csv',
    output_path: str = '../data/clustered_customers.csv',
    n_clusters: int = 5,
    random_state: int = 42,
) -> pd.DataFrame:
    df = load_data(input_path)
    X = preprocess_features(df)
    X_scaled = scale_features(X)
    kmeans = fit_kmeans(X_scaled, n_clusters=n_clusters, random_state=random_state)
    df_out = add_cluster_labels(df, kmeans.labels_)
    save_clustered_data(df_out, output_path)
    return df_out


if __name__ == '__main__':
    input_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'Mall_Customers.csv')
    output_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'clustered_customers.csv')
    try:
        df_result = run_pipeline(input_path=input_path, output_path=output_path)
        print(f'Saved clustered data to: {output_path}')
        print(df_result.head().to_string(index=False))
    except FileNotFoundError as exc:
        print(exc)
