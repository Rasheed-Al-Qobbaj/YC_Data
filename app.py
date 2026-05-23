import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
from collections import Counter
import re

# Page configuration
st.set_page_config(
    page_title="YC Startup Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .header-title {
        color: #FF6600;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('yc_companies_enriched.csv')
    with open('top_keywords.json', 'r') as f:
        keywords = json.load(f)
    return df, keywords

df, keywords = load_data()

# Sidebar filters
st.sidebar.markdown("## 🔍 Filters")
st.sidebar.markdown("---")

# Batch filter
batches = sorted(df['Batch'].unique())
selected_batches = st.sidebar.multiselect(
    "Select Batch(es):",
    batches,
    default=batches
)

# Industry filter
industries = sorted(df['Industry'].dropna().unique())
selected_industries = st.sidebar.multiselect(
    "Select Industry(ies):",
    industries,
    default=industries
)

# Funding filter
st.sidebar.markdown("### Funding Amount")
funding_options = st.sidebar.multiselect(
    "Filter by Funding:",
    df['Total Funding'].unique(),
    default=df['Total Funding'].unique()
)

# Apply filters
filtered_df = df[
    (df['Batch'].isin(selected_batches)) &
    (df['Industry'].isin(selected_industries)) &
    (df['Total Funding'].isin(funding_options))
]

# Main dashboard header
st.markdown('<div class="header-title">🚀 Y Combinator Startup Dashboard</div>', unsafe_allow_html=True)
st.markdown("Explore the latest YC batches, industries, and startup insights")
st.markdown("---")

# Key metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Companies",
        value=len(filtered_df),
        delta=f"out of {len(df)}"
    )

with col2:
    st.metric(
        label="Unique Industries",
        value=len(filtered_df['Industry'].unique())
    )

with col3:
    st.metric(
        label="Batches Represented",
        value=len(filtered_df['Batch'].unique())
    )

with col4:
    st.metric(
        label="Locations",
        value=len(filtered_df['Location'].dropna().unique())
    )

st.markdown("---")

# Row 1: Top Industries and Keywords
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Top 10 Industries")
    industry_counts = filtered_df['Industry'].value_counts().head(10)
    
    fig_industries = px.bar(
        x=industry_counts.values,
        y=industry_counts.index,
        orientation='h',
        labels={'x': 'Number of Companies', 'y': 'Industry'},
        color=industry_counts.values,
        color_continuous_scale='Blues'
    )
    fig_industries.update_layout(
        height=400,
        showlegend=False,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    st.plotly_chart(fig_industries, use_container_width=True)

with col2:
    st.subheader("🔑 Top 20 Keywords from Descriptions")
    keywords_list = list(keywords.items())
    keywords_df = pd.DataFrame(keywords_list, columns=['Keyword', 'Frequency'])
    
    fig_keywords = px.bar(
        keywords_df,
        x='Frequency',
        y='Keyword',
        labels={'Frequency': 'Occurrences', 'Keyword': 'Keyword'},
        color='Frequency',
        color_continuous_scale='Viridis'
    )
    fig_keywords.update_layout(
        height=400,
        showlegend=False,
        margin=dict(l=0, r=0, t=0, b=0),
        yaxis={'categoryorder': 'total ascending'}
    )
    st.plotly_chart(fig_keywords, use_container_width=True)

st.markdown("---")

# Row 2: Batch distribution and funding
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Companies by Batch")
    batch_counts = filtered_df['Batch'].value_counts().sort_index()
    
    fig_batch = px.bar(
        x=batch_counts.index,
        y=batch_counts.values,
        labels={'x': 'Batch', 'y': 'Number of Companies'},
        color=batch_counts.values,
        color_continuous_scale='Oranges'
    )
    fig_batch.update_layout(
        height=400,
        showlegend=False,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    st.plotly_chart(fig_batch, use_container_width=True)

with col2:
    st.subheader("💰 Funding Distribution by Batch")
    # Create a mapping of funding to numeric values for visualization
    funding_map = {
        "$500k (YC Standard)": 500,
        "Undisclosed": 0
    }
    filtered_df_copy = filtered_df.copy()
    filtered_df_copy['Funding_Numeric'] = filtered_df_copy['Total Funding'].map(funding_map)
    
    fig_funding = px.scatter(
        filtered_df_copy,
        x='Batch',
        y='Funding_Numeric',
        color='Industry',
        size='Funding_Numeric',
        hover_data=['Name', 'Description'],
        labels={'Funding_Numeric': 'Funding Amount ($K)', 'Batch': 'Batch'},
        title=None
    )
    fig_funding.update_layout(
        height=400,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    st.plotly_chart(fig_funding, use_container_width=True)

st.markdown("---")

# Row 3: Location distribution
st.subheader("🌍 Top 15 Locations")
location_counts = filtered_df['Location'].dropna().value_counts().head(15)

fig_location = px.bar(
    x=location_counts.values,
    y=location_counts.index,
    orientation='h',
    labels={'x': 'Number of Companies', 'y': 'Location'},
    color=location_counts.values,
    color_continuous_scale='Greens'
)
fig_location.update_layout(
    height=400,
    showlegend=False,
    margin=dict(l=0, r=0, t=0, b=0)
)
st.plotly_chart(fig_location, use_container_width=True)

st.markdown("---")

# Data table with search
st.subheader("📋 Company Directory")

# Search functionality
search_term = st.text_input(
    "🔎 Search companies by name or description:",
    placeholder="e.g., AI, Fintech, San Francisco"
)

if search_term:
    search_term_lower = search_term.lower()
    mask = (
        filtered_df['Name'].str.lower().str.contains(search_term_lower, na=False) |
        filtered_df['Description'].str.lower().str.contains(search_term_lower, na=False) |
        filtered_df['Industry'].str.lower().str.contains(search_term_lower, na=False)
    )
    display_df = filtered_df[mask]
else:
    display_df = filtered_df

# Display dataframe with custom columns
st.markdown(f"**Showing {len(display_df)} companies**")

# Create a display dataframe with formatted columns
display_columns = ['Name', 'Batch', 'Industry', 'Location', 'Description', 'Total Funding', 'Notable Investors', 'URL']
available_columns = [col for col in display_columns if col in display_df.columns]

display_table = display_df[available_columns].copy()

# Format the table
st.dataframe(
    display_table,
    use_container_width=True,
    height=600,
    column_config={
        "Name": st.column_config.TextColumn(width="medium"),
        "Batch": st.column_config.TextColumn(width="small"),
        "Industry": st.column_config.TextColumn(width="small"),
        "Location": st.column_config.TextColumn(width="medium"),
        "Description": st.column_config.TextColumn(width="large"),
        "Total Funding": st.column_config.TextColumn(width="small"),
        "Notable Investors": st.column_config.TextColumn(width="medium"),
        "URL": st.column_config.LinkColumn(width="small")
    }
)

# Footer with statistics
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.info(f"📊 **Total Companies Loaded:** {len(df)}")

with col2:
    st.info(f"🔍 **Currently Displayed:** {len(display_df)}")

with col3:
    st.info(f"🎯 **Batches:** {', '.join(sorted(filtered_df['Batch'].unique()))}")

st.markdown("---")
st.markdown("""
    <div style='text-al    streamlit run app.pyign: center; color: #666; font-size: 0.85rem;'>
    <p>Y Combinator Startup Dashboard | Data as of May 2026</p>
    <p>Built with Streamlit & Plotly</p>
    </div>
""", unsafe_allow_html=True)
