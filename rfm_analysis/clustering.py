import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def scale_rfm_data(rfm_df: pd.DataFrame) -> pd.DataFrame:
    """
    Menerima tabel RFM dan mengembalikannya dalam versi yang sudah di-scaling
    menggunakan StandardScaler.

    Args:
        rfm_df: DataFrame RFM.

    Returns:
        DataFrame RFM yang sudah di-scaling.
    """
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm_df)
    
    # Mengembalikan sebagai DataFrame untuk kemudahan inspeksi (opsional)
    rfm_scaled_df = pd.DataFrame(rfm_scaled, index=rfm_df.index, columns=rfm_df.columns)
    
    return rfm_scaled_df

def find_optimal_k_inertia(scaled_df: pd.DataFrame, max_k: int = 10) -> dict:
    """
    Menghitung inertia (Within-Cluster Sum of Squares) untuk rentang K
    untuk digunakan dalam Elbow Method.

    Args:
        scaled_df: DataFrame RFM yang sudah di-scaling.
        max_k: Jumlah maksimum cluster (K) yang akan diuji.

    Returns:
        Sebuah dictionary di mana key adalah jumlah K dan value adalah nilai inertia.
    """
    inertia = {}
    for k in range(1, max_k + 1):
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(scaled_df)
        inertia[k] = kmeans.inertia_
        
    return inertia

def perform_kmeans(scaled_df: pd.DataFrame, k: int) -> KMeans:
    """
    Menjalankan algoritma K-Means dengan jumlah K yang ditentukan.

    Args:
        scaled_df: DataFrame RFM yang sudah di-scaling.
        k: Jumlah cluster yang diinginkan.

    Returns:
        Objek model KMeans yang sudah di-fit. Label cluster dapat diakses
        melalui atribut `.labels_`.
    """
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(scaled_df)
    
    return kmeans

