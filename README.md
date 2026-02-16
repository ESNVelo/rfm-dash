# RFM Customer Segmentation Dashboard
> Developed by ESNV

An interactive web application built with Streamlit for advanced customer segmentation. This tool processes raw transaction data to identify and group customers based on Recency, Frequency, and Monetary (RFM) metrics, providing clear, actionable insights for marketing and business strategy.

![Application Screenshot](assets/img0.png)

![Application Screenshot](assets/img1.png)

![Application Screenshot](assets/img2.png)

![Application Screenshot](assets/img3.png)

---

## Features

-   **Automated RFM Calculation:** Automatically computes Recency, Frequency, and Monetary values for each customer from an uploaded transaction CSV file.
-   **K-Means Clustering:** Uses the K-Means machine learning algorithm to objectively group customers into distinct segments based on their RFM behavior.
-   **Intuitive Persona Assignment:** Goes beyond "Cluster 0" by assigning descriptive names like 'Champions', 'At-Risk', and 'Loyal Customers' to each segment, making the data immediately understandable.
-   **Interactive Visualizations:**
    -   **3D Scatter Plot:** Explore the distribution of customer segments in an interactive 3D space.
    -   **Distribution Chart:** Quickly understand the size and proportion of each customer segment with a clear bar chart.
-   **Actionable Suggestions:** Provides concrete action items for each persona, helping to guide marketing campaign strategy.
-   **Data Export:** Drill down into each segment and download the corresponding customer list as a CSV file for use in external marketing platforms.

## Tech Stack

-   **Backend & Analysis:** Python
-   **Web Framework:** Streamlit
-   **Data Manipulation:** Pandas
-   **Machine Learning:** Scikit-learn
-   **Visualization:** Plotly, Matplotlib

## Getting Started

Follow these steps to run the application on your local machine.

### Prerequisites
-   Python 3.8+ installed.

### Installation & Launch

Open your terminal, navigate to the project's root folder, and run the following commands:

### 1. Clone the public demonstration repository
```bash
git clone https://github.com/ESNVelo/rfm-dash.git
```
### 2. Navigate into the newly created project directory
```bash
cd rfm-dash
```
### 3. Create and activate a virtual environment.
This keeps project dependencies isolated.
On macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate 

```
On Windows
```bash
python3 -m venv venv
\\venv\\Scripts\\activate
```
### 4. Install the required libraries from the requirements.txt file.
```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application.
```bash
streamlit run app.py
```
