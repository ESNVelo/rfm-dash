import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from plotly.graph_objects import Figure

def create_elbow_plot(inertia_data: dict) -> Figure:
    """Membuat grafik Elbow Method."""
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(list(inertia_data.keys()), list(inertia_data.values()), marker='o', linestyle='--')
    ax.set_title('Bantuan: Menemukan Jumlah Grup Optimal (Elbow Method)', fontsize=16)
    ax.set_xlabel('Jumlah Grup (K)', fontsize=12)
    ax.set_ylabel('Tingkat Variasi dalam Grup (Inertia)', fontsize=12)
    ax.grid(True)
    return fig

def create_3d_scatter_plot(df_with_persona: pd.DataFrame) -> Figure:
    """Membuat plot 3D interaktif dari segmen pelanggan."""
    fig = px.scatter_3d(
        df_with_persona,
        x='Recency', y='Frequency', z='Monetary',
        color='Persona',
        hover_name=df_with_persona.index,
        hover_data={'Persona': False, 'Recency': ':.0f', 'Frequency': ':.0f', 'Monetary': ',.0f'},
        title="Peta Persebaran Grup Pelanggan",
        color_discrete_map={
            '🏆 Juara': '#1f77b4', '❤️ Pelanggan Setia': '#2ca02c', '⭐ Pelanggan Baru': '#ff7f0e',
            '😥 Berisiko': '#d62728', '😴 Tertidur': '#9467bd',
        }
    )
    fig.update_layout(
        margin=dict(l=0, r=0, b=0, t=40),
        legend_title_text='Grup Pelanggan'
    )
    fig.update_traces(marker=dict(size=5, opacity=0.8))
    return fig

def create_persona_bar_chart(summary_df: pd.DataFrame) -> Figure:
    """Membuat grafik batang untuk distribusi jumlah pelanggan per persona."""
    # UBAH DI SINI
    bar_df = summary_df.sort_values('Jumlah_Pelanggan', ascending=False)
    fig = px.bar(
        bar_df,
        x='Persona',
        # UBAH DI SINI
        y='Jumlah_Pelanggan',
        color='Persona',
        title='Distribusi Jumlah Pelanggan per Grup',
        # UBAH DI SINI
        text='Jumlah_Pelanggan'
    )
    # UBAH DI SINI
    fig.update_layout(xaxis_title="Grup Pelanggan", yaxis_title="Jumlah Pelanggan")
    return fig