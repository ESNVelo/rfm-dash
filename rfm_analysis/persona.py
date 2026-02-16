import pandas as pd

def assign_persona_and_actions(cluster_summary: pd.DataFrame) -> dict:
    """
    Memberi nama persona dan saran aksi ke setiap cluster berdasarkan
    karakteristik rata-ratanya.

    Args:
        cluster_summary: DataFrame ringkasan cluster.

    Returns:
        Sebuah dictionary yang memetakan ID cluster ke detail persona (nama & saran).
        Contoh: {0: {'name': '🏆 Juara', 'action': 'Berikan reward, minta testimoni.'}}
    """
    r_median = cluster_summary['Recency'].median()
    f_median = cluster_summary['Frequency'].median()
    m_median = cluster_summary['Monetary'].median()

    persona_map = {}
    for cluster_id, row in cluster_summary.iterrows():
        persona_name = f'Grup Potensial-{cluster_id}'  # Default
        action_suggestion = 'Analisis lebih lanjut untuk menemukan pola unik.' # Default

        # Aturan penamaan persona yang dapat dikustomisasi
        is_champion = (row['Recency'] <= r_median) and (row['Frequency'] > f_median) and (row['Monetary'] > m_median)
        is_loyal = (row['Recency'] <= r_median) and (row['Frequency'] > f_median)
        is_hibernating = (row['Recency'] > r_median) and (row['Frequency'] < f_median) and (row['Monetary'] < m_median)
        is_at_risk = (row['Recency'] > r_median) and (row['Frequency'] <= f_median)
        is_new = (row['Recency'] <= r_median) and (row['Frequency'] <= f_median)

        # Menentukan persona dan saran aksi berdasarkan aturan
        if is_champion:
            persona_name = '🏆 Juara'
            action_suggestion = 'Program loyalitas, akses produk eksklusif, minta testimoni.'
        elif is_loyal:
            persona_name = '❤️ Pelanggan Setia'
            action_suggestion = 'Tawarkan produk baru (up-sell), program membership.'
        elif is_hibernating:
            persona_name = '😴 Tertidur'
            action_suggestion = "Kampanye 'Kami Rindu Anda' dengan diskon re-aktivasi."
        elif is_at_risk:
            persona_name = '😥 Berisiko'
            action_suggestion = 'Kirim survei, tawarkan bantuan personal, jangan beri diskon besar.'
        elif is_new:
            persona_name = '⭐ Pelanggan Baru'
            action_suggestion = 'Panduan selamat datang, penawaran pembelian kedua.'
        
        persona_map[cluster_id] = {'name': persona_name, 'action': action_suggestion}
            
    return persona_map
