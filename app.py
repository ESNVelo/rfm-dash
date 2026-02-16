import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import io

# --- Konfigurasi Halaman & Tema ---
st.set_page_config(page_title="RFM Customer Segmentation", layout="wide", page_icon="🎯")

# --- CSS Kustom (Tema Ungu APEX Suite) ---
st.markdown("""
    <style>
    /* Metric Card Styling */
    div[data-testid="stMetric"] {
        border: 2px solid #9d4edd !important;
        padding: 20px;
        border-radius: 15px;
        background: rgba(157, 78, 221, 0.1) !important;
        box-shadow: 0px 4px 15px rgba(157, 78, 221, 0.3) !important;
    }
    /* Mengubah warna ikon default */
    [data-testid="stAppViewContainer"] [data-testid="stIconMaterial"] { color: #9d4edd !important; }
    [data-testid="stAppViewContainer"] [data-testid="stIconMaterial"] svg { fill: currentColor !important; }
    /* Menambahkan glow pada judul */
    .brand-glow {
        color: #c792ea;
        font-weight: bold;
        text-shadow: 0px 0px 8px rgba(157, 78, 221, 0.5);
    }
    </style>
    """, unsafe_allow_html=True)

# --- Fungsi Analisis (Disatukan untuk kemudahan portabilitas) ---

@st.cache_data
def load_data(uploaded_file):
    try:
        data = pd.read_csv(uploaded_file)
        required_cols = ['CustomerID', 'PurchaseDate', 'TransactionAmount', 'OrderID']
        if not all(col in data.columns for col in required_cols):
            st.error(f"Error: CSV must contain the columns: {', '.join(required_cols)}")
            return None
        data['PurchaseDate'] = pd.to_datetime(data['PurchaseDate'])
        return data
    except Exception as e:
        st.error(f"Failed to load data: {e}")
        return None

def calculate_rfm(data):
    analysis_date = data['PurchaseDate'].max() + pd.DateOffset(1)
    rfm_df = data.groupby('CustomerID').agg({
        'PurchaseDate': lambda date: (analysis_date - date.max()).days,
        'OrderID': 'nunique',
        'TransactionAmount': 'sum'
    })
    rfm_df.rename(columns={'PurchaseDate': 'Recency', 'OrderID': 'Frequency', 'TransactionAmount': 'Monetary'}, inplace=True)
    return rfm_df, analysis_date

def scale_rfm_data(rfm_df):
    scaler = StandardScaler()
    return pd.DataFrame(scaler.fit_transform(rfm_df), index=rfm_df.index, columns=rfm_df.columns)

def find_optimal_k_inertia(rfm_scaled_df):
    inertia = {}
    for k in range(1, 11):
        kmeans = KMeans(n_clusters=k, init='k-means++', max_iter=300, n_init=10, random_state=0)
        kmeans.fit(rfm_scaled_df)
        inertia[k] = kmeans.inertia_
    return inertia

def perform_kmeans(rfm_scaled_df, k):
    kmeans = KMeans(n_clusters=k, init='k-means++', n_init=10, random_state=42)
    kmeans.fit(rfm_scaled_df)
    return kmeans

def assign_persona_and_actions(summary_df):
    summary_df['RFM_Score'] = summary_df['Recency'] * -1 + summary_df['Frequency'] + summary_df['Monetary']
    sorted_clusters = summary_df.sort_values('RFM_Score', ascending=False).index
    personas = [
        {"name": "🏆 Champions", "action": "Reward them. Offer loyalty programs & early access."},
        {"name": "👥 Loyal Customers", "action": "Upsell higher-value products. Ask for reviews."},
        {"name": "🌱 Promising", "action": "Offer membership/loyalty cards, send personalized offers."},
        {"name": "🆕 New Customers", "action": "Provide onboarding support, give a welcome offer."},
        {"name": "👀 Needs Attention", "action": "Send limited-time offers and personalized recommendations."},
        {"name": "😴 At Risk", "action": "Send personalized reactivation campaigns. Offer a meaningful discount."},
        {"name": " hibernating", "action": "Send a 'We Miss You' campaign with a significant offer."},
        {"name": "💔 Lost", "action": "Analyze churn reasons. Send a final survey or a very high-value offer."},
    ]
    persona_map = {}
    for i, cluster_id in enumerate(sorted_clusters):
        persona_index = min(i, len(personas) - 1)
        persona_map[cluster_id] = personas[persona_index]
    return persona_map

# --- Fungsi Visualisasi (Diperbarui dengan Tema Ungu) ---
def create_elbow_plot(inertia_data):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(list(inertia_data.keys()), list(inertia_data.values()), 'bx-', color="#9d4edd")
    plt.style.use('dark_background')
    ax.set_xlabel("Number of Clusters (k)")
    ax.set_ylabel("Inertia")
    ax.set_title("Elbow Method For Optimal k")
    return fig

def create_3d_scatter_plot(df):
    fig = px.scatter_3d(df, x='Recency', y='Frequency', z='Monetary', color='Persona',
                        color_discrete_sequence=px.colors.sequential.Plasma,
                        template='plotly_dark',
                        hover_name='CustomerID',
                        hover_data={'Persona': True, 'Recency': True, 'Frequency': True, 'Monetary': True})
    fig.update_layout(margin=dict(l=0, r=0, b=0, t=0))
    return fig

# --- [PERBAIKAN DI SINI] ---
def create_persona_bar_chart(df):
    # Menggunakan nama kolom yang benar: 'Customer_Count' (dengan underscore)
    fig = px.bar(df, x='Persona', y='Customer_Count', color='Persona',
                 color_discrete_sequence=px.colors.sequential.Plasma,
                 template='plotly_dark',
                 text='Customer_Count')
    fig.update_layout(xaxis_title="", yaxis_title="Number of Customers")
    fig.update_traces(textposition='outside')
    return fig

# --- Antarmuka Aplikasi Streamlit ---

st.title("🎯 RFM Customer Segmentation Dashboard")
st.markdown("Turn transactional data into <span class='brand-glow'>actionable marketing strategies</span>.", unsafe_allow_html=True)
st.divider()

# --- Panel Kontrol (Menggantikan Sidebar) ---
with st.container(border=True):
    col1_ctrl, col2_ctrl = st.columns([1.5, 1])
    with col1_ctrl:
        uploaded_file = st.file_uploader(
            "1. Upload Your Transaction Data (.csv)", type="csv",
            help="File must contain columns: CustomerID, PurchaseDate, TransactionAmount, OrderID"
        )
    with col2_ctrl:
        k_clusters = st.slider(
            "2. Select Number of Customer Segments", min_value=2, max_value=10, value=4,
            help="Use the 'Methodology' tab to help choose the ideal number of segments."
        )

# --- Proses Utama Aplikasi ---
if uploaded_file is not None:
    data = load_data(uploaded_file)
    if data is not None:
        rfm_df, analysis_date = calculate_rfm(data)
        rfm_scaled_df = scale_rfm_data(rfm_df)
        kmeans_model = perform_kmeans(rfm_scaled_df, k_clusters)
        
        rfm_with_clusters = rfm_df.copy().reset_index()
        rfm_with_clusters['Cluster'] = kmeans_model.labels_

        cluster_summary = rfm_with_clusters.groupby('Cluster').agg(
            Recency=('Recency', 'mean'), Frequency=('Frequency', 'mean'),
            Monetary=('Monetary', 'mean'), Customer_Count=('CustomerID', 'count')
        ).reset_index()

        persona_map = assign_persona_and_actions(cluster_summary)
        
        rfm_with_clusters['Persona'] = rfm_with_clusters['Cluster'].map(lambda c: persona_map.get(c, {}).get('name', 'Undefined'))
        cluster_summary['Persona'] = cluster_summary['Cluster'].map(lambda c: persona_map.get(c, {}).get('name', 'Undefined'))
        cluster_summary['Actionable Insight'] = cluster_summary['Cluster'].map(lambda c: persona_map.get(c, {}).get('action', 'N/A'))

        total_revenue = data['TransactionAmount'].sum()
        aov = data['TransactionAmount'].mean()
        total_customers = len(rfm_df)

        segment_monetary = rfm_with_clusters.groupby('Persona')['Monetary'].sum()
        cluster_summary = pd.merge(cluster_summary, segment_monetary.rename('Segment_Total_Revenue'), on='Persona', how='left')
        cluster_summary['Revenue_Contribution'] = (cluster_summary['Segment_Total_Revenue'] / total_revenue) * 100
        cluster_summary['Customer_Proportion'] = (cluster_summary['Customer_Count'] / total_customers) * 100

        # --- Mulai Struktur Tab ---
        tab_summary, tab_details, tab_methodology = st.tabs([
            "📊 Executive Summary", "🔍 Segment Details & Download", "⚙️ Analysis Methodology"
        ])

        with tab_summary:
            st.header("High-Level Business Metrics")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Unique Customers", f"{total_customers:,}")
            col2.metric("Total Revenue", f"Rp {total_revenue:,.0f}")
            col3.metric("Avg. Order Value (AOV)", f"Rp {aov:,.0f}")
            champion_count = cluster_summary.loc[cluster_summary['Persona'] == '🏆 Champions', 'Customer_Count'].sum()
            col4.metric("'Champion' Customers", f"{int(champion_count):,}")

            st.markdown("---")
            col_viz1, col_viz2 = st.columns([2, 1])
            with col_viz1:
                st.subheader("Customer Segments 3D Map")
                fig_3d = create_3d_scatter_plot(rfm_with_clusters)
                st.plotly_chart(fig_3d, use_container_width=True)
            with col_viz2:
                st.subheader("Customer Distribution by Segment")
                bar_fig = create_persona_bar_chart(cluster_summary)
                st.plotly_chart(bar_fig, use_container_width=True)

            st.markdown("---")
            st.subheader("Segment Profiles & Marketing Actions")
            st.dataframe(
                cluster_summary[['Persona', 'Customer_Count', 'Customer_Proportion', 'Revenue_Contribution', 'Recency', 'Frequency', 'Monetary', 'Actionable Insight']],
                column_config={
                    "Customer_Proportion": st.column_config.ProgressColumn("Customer Proportion", format="%.1f%%", min_value=0, max_value=100),
                    "Revenue_Contribution": st.column_config.ProgressColumn("Revenue Contribution", format="%.1f%%", min_value=0, max_value=100),
                    "Monetary": st.column_config.NumberColumn("Avg. Spend", format="Rp %d"),
                    "Recency": st.column_config.NumberColumn("Avg. Recency (Days)"),
                    "Frequency": st.column_config.NumberColumn("Avg. Frequency")
                },
                use_container_width=True
            )

        with tab_details:
            st.header("Explore Segment Details")
            all_personas = cluster_summary['Persona'].unique()
            selected_persona = st.selectbox("Select a customer segment to view details:", options=all_personas)
            
            detailed_df = rfm_with_clusters[rfm_with_clusters['Persona'] == selected_persona].reset_index()
            st.write(f"Displaying {len(detailed_df)} customers in the **{selected_persona}** segment.")
            st.dataframe(detailed_df[['CustomerID', 'Recency', 'Frequency', 'Monetary']])

            csv_data = detailed_df[['CustomerID', 'Recency', 'Frequency', 'Monetary', 'Persona']].to_csv(index=False).encode('utf-8')
            st.download_button(
                label=f"📥 Download List of '{selected_persona}' Customers",
                data=csv_data,
                file_name=f'customers_{selected_persona.replace(" ", "_").lower()}.csv',
                mime='text/csv'
            )

        with tab_methodology:

            st.subheader("What is RFM Analysis?")
            st.markdown("""
                RFM stands for **Recency**, **Frequency**, and **Monetary** value. It is a marketing analysis technique used to identify a company's best customers by measuring and analyzing their spending habits.
                - **Recency:** How recently did a customer make a purchase?
                - **Frequency:** How often do they purchase?
                - **Monetary:** How much money do they spend?
                By grouping customers based on these three metrics, businesses can create more personalized and effective marketing campaigns.
                """)
else:
    st.info("☝️ Start by uploading your transaction data file in the settings panel above.")
