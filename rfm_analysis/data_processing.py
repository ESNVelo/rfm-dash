import pandas as pd
from datetime import datetime

def load_data(uploaded_file) -> pd.DataFrame:
    """
    Memuat data dari file yang diunggah Streamlit dan melakukan pra-pemrosesan dasar.

    Args:
        uploaded_file: Objek file yang diunggah dari st.file_uploader.

    Returns:
        DataFrame Pandas yang berisi data transaksi yang sudah bersih.
        Mengembalikan None jika file tidak dapat dimuat.
    """
    try:
        df = pd.read_csv(uploaded_file)
        # Pastikan kolom yang diperlukan ada
        required_columns = ['CustomerID', 'PurchaseDate', 'TransactionAmount', 'OrderID']
        if not all(col in df.columns for col in required_columns):
            # Jika ada kolom yang hilang, kita bisa mengembalikan error atau None
            # Untuk aplikasi Streamlit, lebih baik mengembalikan None dan menampilkannya di UI
            return None
            
        # Ubah PurchaseDate menjadi tipe data datetime
        df['PurchaseDate'] = pd.to_datetime(df['PurchaseDate'])
        return df
    except Exception as e:
        # Menangani error jika file tidak valid atau masalah lain saat memuat
        print(f"Error memuat data: {e}")
        return None


def calculate_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menghitung nilai Recency, Frequency, dan Monetary dari data transaksi.

    Args:
        df: DataFrame transaksi yang sudah bersih.

    Returns:
        DataFrame dengan nilai RFM untuk setiap CustomerID.
    """
    # Tentukan tanggal analisis: satu hari setelah transaksi terakhir dalam data
    analysis_date = df['PurchaseDate'].max() + pd.DateOffset(days=1)
    
    # Hitung nilai R, F, M
    rfm = df.groupby('CustomerID').agg(
        Recency=('PurchaseDate', lambda date: (analysis_date - date.max()).days),
        Frequency=('OrderID', 'count'),
        Monetary=('TransactionAmount', 'sum')
    )
    
    return rfm, analysis_date

