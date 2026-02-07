import pandas as pd
import streamlit as st

DATA_PATH = 'data/attrition.csv'

def load_data():
    df = pd.read_csv(DATA_PATH)
    return df

@st.cache_data
def get_data():
    return load_data()

def classify_stability(df, threshold):
    df['Status'] = df['AttritionRate'].apply(lambda x: 'Stable' if x < threshold else 'Unstable')
    return df

def show_dashboard():
    st.title('City Attrition Dashboard')
    df = get_data()

    clusters = ['All'] + sorted(df['Cluster'].unique())
    selected_cluster = st.selectbox('Select Cluster', clusters)

    threshold = st.slider('Attrition Threshold for Stability (%)', min_value=0.0, max_value=100.0, value=12.0, step=0.5)

    if selected_cluster != 'All':
        df = df[df['Cluster'] == selected_cluster]

    df = classify_stability(df, threshold)

    st.subheader('City Classification')

    st.dataframe(df[['Cluster','City','AttritionRate','Status']])

    st.subheader('Top 50% Highest Attrition Cities')
    top_n = int(len(df) * 0.5)
    st.dataframe(df.sort_values('AttritionRate', ascending=False).head(top_n)[['City','AttritionRate']])

    st.subheader('Bottom 30% Lowest Attrition Cities')
    bottom_n = int(len(df) * 0.3)
    st.dataframe(df.sort_values('AttritionRate').head(bottom_n)[['City','AttritionRate']])

if __name__ == '__main__':
    show_dashboard()
