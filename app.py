import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# ==========================================
# 1. PAGE CONFIGURATION & STYLING
# ==========================================
st.set_page_config(
    page_title="Executive Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject custom CSS for sleek modern visuals
st.markdown("""
    <style>
    /* Metric Card Styling */
    div[data-testid="stMetric"] {
        background-color: #1f2937;
        border: 1px solid #374151;
        border-radius: 10px;
        padding: 16px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }
    
    /* Subtle hover effect for cards */
    div[data-testid="stMetric"]:hover {
        border-color: #3b82f6;
        transition: border-color 0.3s ease;
    }
    
    /* Header styling */
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #f3f4f6;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.0rem;
        color: #9ca3af;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# 2. DATA GENERATOR / LOADER
# ==========================================
@st.cache_data
def load_sample_data():
    """Generates realistic sample sales dataset."""
    np.random.seed(42)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)
    
    dates = [start_date + timedelta(days=np.random.randint(0, 180)) for _ in range(1200)]
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America']
    channels = ['Online Store', 'Retail Store', 'Wholesale']
    
    data = []
    for d in dates:
        cat = np.random.choice(categories, p=[0.3, 0.25, 0.2, 0.15, 0.1])
        reg = np.random.choice(regions, p=[0.4, 0.3, 0.2, 0.1])
        channel = np.random.choice(channels, p=[0.6, 0.3, 0.1])
        
        # Category base pricing
        base_price = {
            'Electronics': (150, 800),
            'Clothing': (25, 120),
            'Home & Kitchen': (40, 300),
            'Books': (10, 45),
            'Sports': (30, 200)
        }[cat]
        
        unit_price = round(np.random.uniform(base_price[0], base_price[1]), 2)
        qty = np.random.randint(1, 8)
        revenue = round(unit_price * qty, 2)
        rating = round(np.random.uniform(3.5, 5.0), 1)
        
        data.append({
            'Date': d,
            'Category': cat,
            'Region': reg,
            'Sales Channel': channel,
            'Unit Price ($)': unit_price,
            'Quantity': qty,
            'Revenue ($)': revenue,
            'Customer Rating': rating
        })
        
    df = pd.DataFrame(data)
    df = df.sort_values(by='Date').reset_index(drop=True)
    return df


# ==========================================
# 3. SIDEBAR FILTERS & DATA SOURCE TOGGLE
# ==========================================
st.sidebar.image("https://img.icons8.com/color/96/dashboard-layout.png", width=70)
st.sidebar.title("Dashboard Controls")

# Data Upload Option
uploaded_file = st.sidebar.file_uploader("Upload CSV Data (Optional)", type=["csv"])

if uploaded_file is not None:
    try:
        raw_df = pd.read_csv(uploaded_file)
        if 'Date' in raw_df.columns:
            raw_df['Date'] = pd.to_datetime(raw_df['Date'])
        st.sidebar.success("Custom Dataset Loaded!")
    except Exception as e:
        st.sidebar.error(f"Error loading file: {e}")
        raw_df = load_sample_data()
else:
    raw_df = load_sample_data()

st.sidebar.markdown("---")
st.sidebar.subheader("Filters")

# Date range filter
min_date = raw_df['Date'].min().date()
max_date = raw_df['Date'].max().date()

selected_date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Category filter
all_categories = sorted(raw_df['Category'].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Product Category",
    options=all_categories,
    default=all_categories
)

# Region filter
all_regions = sorted(raw_df['Region'].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Region",
    options=all_regions,
    default=all_regions
)

# Filter Dataset based on user selections
filtered_df = raw_df.copy()

if isinstance(selected_date_range, tuple) and len(selected_date_range) == 2:
    start_d, end_d = selected_date_range
    filtered_df = filtered_df[
        (filtered_df['Date'].dt.date >= start_d) & 
        (filtered_df['Date'].dt.date <= end_d)
    ]

if selected_categories:
    filtered_df = filtered_df[filtered_df['Category'].isin(selected_categories)]

if selected_regions:
    filtered_df = filtered_df[filtered_df['Region'].isin(selected_regions)]


# ==========================================
# 4. MAIN HEADER & KPI METRICS
# ==========================================
st.markdown('<div class="main-title">📈 Executive Sales & Performance Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Real-time business insights, sales trends, and regional performance breakdown.</div>', unsafe_allow_html=True)

if filtered_df.empty:
    st.warning("⚠️ No data available matching the selected filters. Please adjust your filters in the sidebar.")
    st.stop()

# Calculations for KPI Cards
total_revenue = filtered_df['Revenue ($)'].sum()
total_orders = len(filtered_df)
avg_order_value = filtered_df['Revenue ($)'].mean() if total_orders > 0 else 0
avg_rating = filtered_df['Customer Rating'].mean() if total_orders > 0 else 0

# Display Top KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Revenue",
        value=f"${total_revenue:,.2f}",
        delta="+8.4% vs prev period"
    )

with col2:
    st.metric(
        label="Total Transactions",
        value=f"{total_orders:,}",
        delta="+5.1%"
    )

with col3:
    st.metric(
        label="Avg Order Value",
        value=f"${avg_order_value:,.2f}",
        delta="+2.3%"
    )

with col4:
    st.metric(
        label="Avg Customer Rating",
        value=f"⭐ {avg_rating:.2f} / 5.0",
        delta="+0.2 rating"
    )

st.markdown("---")

# ==========================================
# 5. CHARTS & VISUALIZATIONS
# ==========================================

tab1, tab2 = st.tabs(["📊 Main Overview", "🔍 Detailed Insights"])

with tab1:
    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.subheader("Revenue Trend Over Time")
        daily_revenue = filtered_df.groupby(filtered_df['Date'].dt.to_period('D'))['Revenue ($)'].sum().reset_index()
        daily_revenue['Date'] = daily_revenue['Date'].dt.to_timestamp()

        fig_trend = px.line(
            daily_revenue,
            x='Date',
            y='Revenue ($)',
            labels={'Revenue ($)': 'Revenue ($USD)', 'Date': 'Date'},
            template="plotly_dark",
            color_discrete_sequence=["#3b82f6"]
        )
        fig_trend.update_traces(fill='tozeroy', fillcolor='rgba(59, 130, 246, 0.15)')
        fig_trend.update_layout(margin=dict(l=20, r=20, t=30, b=20), height=380)
        st.plotly_chart(fig_trend, use_container_width=True)

    with col_right:
        st.subheader("Regional Share")
        region_df = filtered_df.groupby('Region')['Revenue ($)'].sum().reset_index()
        fig_donut = px.pie(
            region_df,
            values='Revenue ($)',
            names='Region',
            hole=0.55,
            template="plotly_dark",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_donut.update_layout(margin=dict(l=10, r=10, t=30, b=10), height=380)
        st.plotly_chart(fig_donut, use_container_width=True)

    st.markdown("---")

    col_b1, col_b2 = st.columns(2)

    with col_b1:
        st.subheader("Revenue by Category & Region")
        cat_reg_df = filtered_df.groupby(['Category', 'Region'])['Revenue ($)'].sum().reset_index()
        fig_bar = px.bar(
            cat_reg_df,
            x='Category',
            y='Revenue ($)',
            color='Region',
            barmode='group',
            template="plotly_dark",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig_bar.update_layout(margin=dict(l=20, r=20, t=30, b=20), height=360)
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_b2:
        st.subheader("Sales Channel Distribution")
        channel_df = filtered_df.groupby('Sales Channel')['Revenue ($)'].sum().reset_index()
        fig_channel = px.bar(
            channel_df,
            x='Revenue ($)',
            y='Sales Channel',
            orientation='h',
            template="plotly_dark",
            color='Sales Channel',
            color_discrete_sequence=px.colors.qualitative.Emerald
        )
        fig_channel.update_layout(margin=dict(l=20, r=20, t=30, b=20), height=360, showlegend=False)
        st.plotly_chart(fig_channel, use_container_width=True)

with tab2:
    st.subheader("Price vs. Quantity Sold (Bubble Analysis)")
    fig_scatter = px.scatter(
        filtered_df,
        x='Unit Price ($)',
        y='Quantity',
        size='Revenue ($)',
        color='Category',
        hover_data=['Customer Rating', 'Sales Channel'],
        template="plotly_dark",
        color_discrete_sequence=px.colors.qualitative.Bold
    )
    fig_scatter.update_layout(height=450)
    st.plotly_chart(fig_scatter, use_container_width=True)


# ==========================================
# 6. RAW DATA TABLE & EXPORT
# ==========================================
st.markdown("---")
st.subheader("📋 Dataset Inspection & Export")

with st.expander("Click to view and export raw records"):
    st.dataframe(
        filtered_df.style.format({
            'Unit Price ($)': '${:,.2f}',
            'Revenue ($)': '${:,.2f}',
            'Customer Rating': '{:.1f}'
        }),
        use_container_width=True,
        height=300
    )
    
    # Download Button
    csv_data = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=csv_data,
        file_name=f"sales_dashboard_export_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )

st.markdown("""
<div style="text-align: center; color: #6b7280; margin-top: 30px; font-size: 0.85rem;">
    Python Dashboard built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
