import streamlit as st
import requests
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go

BASE_URL = "http://127.0.0.1:8000"

def load_custom_css():
    st.markdown("""
        <style>
        /* Main theme colors */
        :root {
            --primary-color: #1f77b4;
            --secondary-color: #ff7f0e;
            --success-color: #2ecc71;
            --danger-color: #e74c3c;
            --warning-color: #f39c12;
            --info-color: #3498db;
        }
        
        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        
        /* Custom metric cards */
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            color: white;
            text-align: center;
            margin: 10px 0;
        }
        
        .metric-card-income {
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        }
        
        .metric-card-expense {
            background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
        }
        
        .metric-card-balance {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        }
        
        .metric-value {
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }
        
        .metric-label {
            font-size: 1em;
            opacity: 0.9;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        /* Dashboard header */
        .dashboard-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 30px;
            border-radius: 15px;
            color: white;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .dashboard-header h1 {
            margin: 0;
            font-size: 2.5em;
        }
        
        .dashboard-header p {
            margin: 10px 0 0 0;
            opacity: 0.9;
        }
        
        /* Auth cards */
        .auth-container {
            max-width: 450px;
            margin: 50px auto;
            padding: 40px;
            background: white;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        }
        
        [data-testid="stSidebar"] * {
            color: white !important;
        }
        
        /* Button styling */
        .stButton>button {
            width: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
        }
        
        /* Table styling */
        .dataframe {
            border-radius: 10px;
            overflow: hidden;
        }
        
        /* Chart container */
        .chart-container {
            background: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
            margin: 20px 0;
        }
        
        /* Section headers */
        .section-header {
            font-size: 1.5em;
            font-weight: 600;
            margin: 30px 0 15px 0;
            color: #2c3e50;
            border-left: 4px solid #667eea;
            padding-left: 15px;
        }
        
        /* Quick stats cards */
        .quick-stat {
            background: white;
            padding: 15px;
            border-radius: 10px;
            border-left: 4px solid #667eea;
            margin: 10px 0;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        }
        
        /* Form styling */
        .stTextInput>div>div>input,
        .stNumberInput>div>div>input,
        .stSelectbox>div>div>select {
            border-radius: 8px;
            border: 2px solid #e0e0e0;
            padding: 10px;
        }
        
        .stTextInput>div>div>input:focus,
        .stNumberInput>div>div>input:focus,
        .stSelectbox>div>div>select:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1);
        }
        </style>
    """, unsafe_allow_html=True)

def format_currency(amount):
    """Format number as currency"""
    return f"₹{amount:,.2f}"

def create_metric_card(label, value, color_class=""):
    """Create a custom metric card"""
    return f"""
        <div class="metric-card {color_class}">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
    """

def show_dashboard_header(user_info=None):
    """Display dashboard header"""
    current_time = datetime.now().strftime("%B %d, %Y")
    st.markdown(f"""
        <div class="dashboard-header">
            <h1>💰 Finance Dashboard</h1>
            <p>Welcome back! Here's your financial overview for {current_time}</p>
        </div>
    """, unsafe_allow_html=True)

st.set_page_config(
    page_title="Finance Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_custom_css()

if "token" not in st.session_state:
    st.session_state.token = None
if "user_info" not in st.session_state:
    st.session_state.user_info = None

if not st.session_state.token:
    # Center the auth form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Logo/Title
        st.markdown("""
            <div style='text-align: center; margin-bottom: 30px;'>
                <h1 style='font-size: 3em; margin: 0;'>💰</h1>
                <h2 style='color: #667eea; margin: 10px 0;'>Finance Dashboard</h2>
                <p style='color: #7f8c8d;'>Manage your finances with ease</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Auth tabs
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])
        
        # -------- LOGIN TAB --------
        with tab1:
            st.markdown("<br>", unsafe_allow_html=True)
            
            with st.form("login_form"):
                email = st.text_input("📧 Email Address", placeholder="your.email@example.com")
                password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
                
                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    login_btn = st.form_submit_button("Login", use_container_width=True)
                with col_btn2:
                    st.markdown("<div style='padding: 8px 0;'></div>", unsafe_allow_html=True)
                
                if login_btn:
                    if not email or not password:
                        st.error("Please fill in all fields")
                    else:
                        with st.spinner("Logging in..."):
                            try:
                                res = requests.post(
                                    f"{BASE_URL}/auth/login",
                                    json={"email": email, "password": password}
                                )
                                
                                if res.status_code == 200:
                                    data = res.json()
                                    st.session_state.token = data["access_token"]
                                    st.session_state.user_info = data.get("user", {})
                                    st.success("✅ Login successful!")
                                    st.rerun()
                                else:
                                    st.error(f"❌ {res.json().get('detail', 'Login failed')}")
                            except Exception as e:
                                st.error(f"❌ Connection error: {str(e)}")
        
        # -------- REGISTER TAB --------
        with tab2:
            st.markdown("<br>", unsafe_allow_html=True)
            
            with st.form("register_form"):
                name = st.text_input("👤 Full Name", placeholder="John Doe")
                email = st.text_input("📧 Email Address", placeholder="your.email@example.com")
                password = st.text_input("🔒 Password", type="password", placeholder="Create a strong password")
                confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Re-enter your password")
                
                role = st.selectbox(
                    "👔 Select Role",
                    ["viewer", "analyst", "admin"],
                    help="Viewer: Read-only | Analyst: Analytics access | Admin: Full access"
                )
                
                register_btn = st.form_submit_button("Create Account", use_container_width=True)
                
                if register_btn:
                    if not all([name, email, password, confirm_password]):
                        st.error("Please fill in all fields")
                    elif password != confirm_password:
                        st.error("Passwords do not match")
                    elif len(password) < 6:
                        st.error("Password must be at least 6 characters")
                    else:
                        with st.spinner("Creating account..."):
                            try:
                                res = requests.post(
                                    f"{BASE_URL}/auth/register",
                                    json={
                                        "name": name,
                                        "email": email,
                                        "password": password,
                                        "role": role
                                    }
                                )
                                
                                if res.status_code == 200:
                                    st.success("✅ Account created successfully! Please login.")
                                else:
                                    st.error(f"❌ {res.json().get('detail', 'Registration failed')}")
                            except Exception as e:
                                st.error(f"❌ Connection error: {str(e)}")

else:
    headers = {"Authorization": f"Bearer {st.session_state.token}"}
    
    # ============================================
    # SIDEBAR
    # ============================================
    with st.sidebar:
        st.markdown("<br>", unsafe_allow_html=True)
        
        # User info
        user_info = st.session_state.user_info or {}
        st.markdown(f"""
            <div style='text-align: center; padding: 20px; background: rgba(255,255,255,0.1); border-radius: 10px; margin-bottom: 20px;'>
                <div style='font-size: 3em;'>👤</div>
                <div style='font-size: 1.2em; font-weight: 600; margin-top: 10px;'>{user_info.get('name', 'User')}</div>
                <div style='font-size: 0.9em; opacity: 0.8;'>{user_info.get('role', 'viewer').title()}</div>
            </div>
        """, unsafe_allow_html=True)
        
        # Navigation
        st.markdown("### 📍 Navigation")
        menu = st.radio(
            "Select Page",
            ["📊 Dashboard", "➕ Add Record", "📄 View Records", "📈 Analytics"],
            label_visibility="collapsed"
        )
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Logout button
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.token = None
            st.session_state.user_info = None
            st.rerun()
        
        # Footer
        st.markdown("---")
        st.markdown("""
            <div style='text-align: center; font-size: 0.8em; opacity: 0.7;'>
                Finance Dashboard v2.0<br>
                © 2024 All Rights Reserved
            </div>
        """, unsafe_allow_html=True)
    
    if menu == "📊 Dashboard":
        show_dashboard_header()
        
        # Fetch summary data
        try:
            res = requests.get(f"{BASE_URL}/dashboard/summary", headers=headers)
            
            if res.status_code == 200:
                data = res.json()
                
                # Display metric cards
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown(
                        create_metric_card(
                            "Total Income",
                            format_currency(data.get("total_income", 0)),
                            "metric-card-income"
                        ),
                        unsafe_allow_html=True
                    )
                
                with col2:
                    st.markdown(
                        create_metric_card(
                            "Total Expense",
                            format_currency(data.get("total_expense", 0)),
                            "metric-card-expense"
                        ),
                        unsafe_allow_html=True
                    )
                
                with col3:
                    net_balance = data.get("net_balance", 0)
                    st.markdown(
                        create_metric_card(
                            "Net Balance",
                            format_currency(net_balance),
                            "metric-card-balance"
                        ),
                        unsafe_allow_html=True
                    )
            else:
                st.error("Failed to fetch dashboard summary")
        except Exception as e:
            st.error(f"Error: {str(e)}")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Two column layout for charts
        col1, col2 = st.columns(2)
        
        # Category Breakdown Chart
        with col1:
            st.markdown('<div class="section-header">📊 Category Breakdown</div>', unsafe_allow_html=True)
            
            try:
                res = requests.get(f"{BASE_URL}/dashboard/categories", headers=headers)
                
                if res.status_code == 200:
                    cat_data = res.json()
                    
                    if cat_data:
                        df_cat = pd.DataFrame(cat_data)
                        
                        # Create a pie chart using Plotly
                        fig = px.pie(
                            df_cat,
                            values='total',
                            names='category',
                            title='Spending by Category',
                            color_discrete_sequence=px.colors.qualitative.Set3
                        )
                        fig.update_traces(textposition='inside', textinfo='percent+label')
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("📭 No category data available yet")
            except Exception as e:
                st.error(f"Error loading categories: {str(e)}")
        
        # Monthly Trends Chart
        with col2:
            st.markdown('<div class="section-header">📈 Monthly Trends</div>', unsafe_allow_html=True)
            
            try:
                res = requests.get(f"{BASE_URL}/dashboard/trends", headers=headers)
                
                if res.status_code == 200:
                    trend_data = res.json()
                    
                    if trend_data:
                        df_trend = pd.DataFrame(trend_data)
                        df_trend["month_year"] = df_trend["month"].astype(str) + "/" + df_trend["year"].astype(str)
                        
                        # Create line chart using Plotly
                        fig = go.Figure()
                        fig.add_trace(go.Scatter(
                            x=df_trend["month_year"],
                            y=df_trend["total"],
                            mode='lines+markers',
                            name='Total',
                            line=dict(color='#667eea', width=3),
                            marker=dict(size=8)
                        ))
                        fig.update_layout(
                            title='Monthly Spending Trend',
                            xaxis_title='Month',
                            yaxis_title='Amount (₹)',
                            height=400,
                            hovermode='x unified'
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("📭 No trend data available yet")
            except Exception as e:
                st.error(f"Error loading trends: {str(e)}")
        
        # Recent transactions
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-header">🕒 Recent Transactions</div>', unsafe_allow_html=True)
        
        try:
            res = requests.get(f"{BASE_URL}/records", headers=headers)
            
            if res.status_code == 200:
                records = res.json()
                if isinstance(records, dict):
                    records = records.get("data", [])
                
                if records:
                    df_recent = pd.DataFrame(records).head(5)
                    
                    # Format the dataframe
                    if 'amount' in df_recent.columns:
                        df_recent['amount'] = df_recent['amount'].apply(lambda x: format_currency(x))
                    if 'date' in df_recent.columns:
                        df_recent['date'] = pd.to_datetime(df_recent['date']).dt.strftime('%Y-%m-%d')
                    
                    st.dataframe(df_recent, use_container_width=True, hide_index=True)
                else:
                    st.info("📭 No recent transactions")
        except Exception as e:
            st.error(f"Error loading recent transactions: {str(e)}")
    
    elif menu == "➕ Add Record":
        st.markdown('<div class="dashboard-header"><h1>➕ Add New Record</h1><p>Track your income and expenses</p></div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            with st.form("add_record_form", clear_on_submit=True):
                st.markdown("### 💵 Transaction Details")
                
                # Type selector with visual feedback
                type_ = st.selectbox(
                    "Transaction Type",
                    ["income", "expense"],
                    format_func=lambda x: f"💰 Income" if x == "income" else f"💸 Expense"
                )
                
                # Amount input
                amount = st.number_input(
                    "Amount (₹)",
                    min_value=1.0,
                    step=100.0,
                    help="Enter the transaction amount"
                )
                
                # Category input with suggestions
                category = st.text_input(
                    "Category",
                    placeholder="e.g., Food, Salary, Transport, Shopping",
                    help="Categorize your transaction for better tracking"
                )
                
                # Date picker
                date = st.date_input(
                    "Date",
                    value=datetime.today(),
                    max_value=datetime.today()
                )
                
                # Notes
                notes = st.text_area(
                    "Notes (Optional)",
                    placeholder="Add any additional details...",
                    height=100
                )
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Submit button
                submitted = st.form_submit_button("💾 Save Transaction", use_container_width=True)
                
                if submitted:
                    if not category:
                        st.error("❌ Please enter a category")
                    else:
                        try:
                            res = requests.post(
                                f"{BASE_URL}/records",
                                headers=headers,
                                json={
                                    "amount": amount,
                                    "type": type_,
                                    "category": category,
                                    "date": str(date) + "T00:00:00",
                                    "notes": notes
                                }
                            )
                            
                            if res.status_code == 200:
                                st.success("✅ Transaction added successfully!")
                                st.balloons()
                            else:
                                st.error(f"❌ {res.json().get('detail', 'Error adding record')}")
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
            
            # Quick tips
            st.markdown("---")
            st.markdown("""
                <div style='background: #f8f9fa; padding: 15px; border-radius: 10px; border-left: 4px solid #667eea;'>
                    <strong>💡 Quick Tips:</strong>
                    <ul>
                        <li>Use consistent category names for better analytics</li>
                        <li>Add notes to remember important details later</li>
                        <li>Review your dashboard regularly to track spending patterns</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
    
    elif menu == "📄 View Records":
        st.markdown('<div class="dashboard-header"><h1>📄 Transaction History</h1><p>View and manage all your financial records</p></div>', unsafe_allow_html=True)
        
        # Filters
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            filter_type = st.selectbox("Filter by Type", ["All", "income", "expense"])
        
        with col2:
            filter_category = st.text_input("Filter by Category", placeholder="Enter category...")
        
        with col3:
            date_from = st.date_input("From Date", value=datetime.today() - timedelta(days=30))
        
        with col4:
            date_to = st.date_input("To Date", value=datetime.today())
        
        # Fetch records
        try:
            res = requests.get(f"{BASE_URL}/records", headers=headers)
            
            if res.status_code == 200:
                records = res.json()
                if isinstance(records, dict):
                    records = records.get("data", [])
                
                if records:
                    df = pd.DataFrame(records)
                    
                    # Apply filters
                    if filter_type != "All":
                        df = df[df['type'] == filter_type]
                    
                    if filter_category:
                        df = df[df['category'].str.contains(filter_category, case=False, na=False)]
                    
                    if 'date' in df.columns:
                        df['date'] = pd.to_datetime(df['date'])
                        df = df[(df['date'].dt.date >= date_from) & (df['date'].dt.date <= date_to)]
                    
                    # Display summary
                    if not df.empty:
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("📊 Total Records", len(df))
                        
                        with col2:
                            income_total = df[df['type'] == 'income']['amount'].sum() if 'income' in df['type'].values else 0
                            st.metric("💰 Total Income", format_currency(income_total))
                        
                        with col3:
                            expense_total = df[df['type'] == 'expense']['amount'].sum() if 'expense' in df['type'].values else 0
                            st.metric("💸 Total Expense", format_currency(expense_total))
                        
                        st.markdown("<br>", unsafe_allow_html=True)
                        
                        # Format and display table
                        df_display = df.copy()
                        if 'amount' in df_display.columns:
                            df_display['amount'] = df_display['amount'].apply(lambda x: format_currency(x))
                        if 'date' in df_display.columns:
                            df_display['date'] = df_display['date'].dt.strftime('%Y-%m-%d')
                        if 'type' in df_display.columns:
                            df_display['type'] = df_display['type'].apply(lambda x: f"💰 {x.title()}" if x == 'income' else f"💸 {x.title()}")
                        
                        st.dataframe(
                            df_display,
                            use_container_width=True,
                            hide_index=True,
                            height=400
                        )
                        
                        # Export option
                        csv = df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download as CSV",
                            data=csv,
                            file_name=f"transactions_{datetime.now().strftime('%Y%m%d')}.csv",
                            mime="text/csv"
                        )
                    else:
                        st.info("🔍 No records match your filters")
                else:
                    st.info("📭 No records found. Start by adding your first transaction!")
            else:
                st.error("❌ Error fetching records")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    elif menu == "📈 Analytics":
        st.markdown('<div class="dashboard-header"><h1>📈 Advanced Analytics</h1><p>Deep dive into your financial patterns</p></div>', unsafe_allow_html=True)
        
        try:
            # Fetch all records for analysis
            res = requests.get(f"{BASE_URL}/records", headers=headers)
            
            if res.status_code == 200:
                records = res.json()
                if isinstance(records, dict):
                    records = records.get("data", [])
                
                if records:
                    df = pd.DataFrame(records)
                    df['date'] = pd.to_datetime(df['date'])
                    df['month'] = df['date'].dt.to_period('M')
                    
                    # Income vs Expense over time
                    st.markdown('<div class="section-header">💹 Income vs Expense Trends</div>', unsafe_allow_html=True)
                    
                    monthly_summary = df.groupby(['month', 'type'])['amount'].sum().reset_index()
                    monthly_summary['month'] = monthly_summary['month'].astype(str)
                    
                    fig = px.bar(
                        monthly_summary,
                        x='month',
                        y='amount',
                        color='type',
                        barmode='group',
                        title='Monthly Income vs Expense',
                        color_discrete_map={'income': '#2ecc71', 'expense': '#e74c3c'}
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Top categories
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown('<div class="section-header">🏆 Top Expense Categories</div>', unsafe_allow_html=True)
                        expense_df = df[df['type'] == 'expense']
                        if not expense_df.empty:
                            top_expenses = expense_df.groupby('category')['amount'].sum().sort_values(ascending=False).head(5)
                            
                            fig = px.bar(
                                x=top_expenses.values,
                                y=top_expenses.index,
                                orientation='h',
                                title='Top 5 Expense Categories',
                                color=top_expenses.values,
                                color_continuous_scale='Reds'
                            )
                            fig.update_layout(height=350, showlegend=False)
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.info("No expense data available")
                    
                    with col2:
                        st.markdown('<div class="section-header">💰 Income Sources</div>', unsafe_allow_html=True)
                        income_df = df[df['type'] == 'income']
                        if not income_df.empty:
                            income_sources = income_df.groupby('category')['amount'].sum().sort_values(ascending=False)
                            
                            fig = px.pie(
                                values=income_sources.values,
                                names=income_sources.index,
                                title='Income Distribution',
                                color_discrete_sequence=px.colors.sequential.Greens_r
                            )
                            fig.update_layout(height=350)
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.info("No income data available")
                    
                    # Savings rate
                    st.markdown('<div class="section-header">💎 Savings Analysis</div>', unsafe_allow_html=True)
                    
                    total_income = df[df['type'] == 'income']['amount'].sum()
                    total_expense = df[df['type'] == 'expense']['amount'].sum()
                    savings = total_income - total_expense
                    savings_rate = (savings / total_income * 100) if total_income > 0 else 0
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Total Savings", format_currency(savings))
                    
                    with col2:
                        st.metric("Savings Rate", f"{savings_rate:.1f}%")
                    
                    with col3:
                        avg_monthly_expense = df[df['type'] == 'expense'].groupby('month')['amount'].sum().mean()
                        st.metric("Avg Monthly Expense", format_currency(avg_monthly_expense))
                    
                else:
                    st.info("📭 No data available for analysis. Start adding transactions!")
            else:
                st.error("❌ Error fetching data")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")