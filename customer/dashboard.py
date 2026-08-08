"""
Professional E-Commerce Analytics Dashboard
Built with: Plotly Dash (Power BI equivalent — runs in browser)
Run: python dashboard.py  →  open http://127.0.0.1:8050
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import dash
from dash import dcc, html, Input, Output, dash_table
import warnings

warnings.filterwarnings('ignore')

# ─── LOAD DATA ────────────────────────────────────────────────
FILE_PATH = r'c:\Users\rajjj\Desktop\Internship\customer\ecommerce_customer_data_custom_ratios.csv'
print("[*] Loading dataset...")
df_raw = pd.read_csv(FILE_PATH)
df_raw['Purchase Date'] = pd.to_datetime(df_raw['Purchase Date'])
df_raw['Year']       = df_raw['Purchase Date'].dt.year.astype(str)
df_raw['Month']      = df_raw['Purchase Date'].dt.month
df_raw['Month_Name'] = df_raw['Purchase Date'].dt.strftime('%b')
df_raw['Quarter']    = 'Q' + df_raw['Purchase Date'].dt.quarter.astype(str)
df_raw['Returns']    = pd.to_numeric(df_raw['Returns'], errors='coerce').fillna(0)
bins   = [0, 24, 34, 44, 54, 64, 200]
labels = ['<25', '25–34', '35–44', '45–54', '55–64', '65+']
df_raw['Age_Group'] = pd.cut(df_raw['Customer Age'], bins=bins, labels=labels)
print(f"[OK] {len(df_raw):,} records loaded")

# ─── COLOR PALETTE ────────────────────────────────────────────
BG       = '#0F0F1A'
CARD_BG  = '#1A1A2E'
CARD2_BG = '#16213E'
BORDER   = '#2A2A4A'
TEXT     = '#E0E0E0'
MUTED    = '#888888'
BLUE     = '#4361EE'
PURPLE   = '#7209B7'
PINK     = '#F72585'
CYAN     = '#4CC9F0'
GREEN    = '#06D6A0'
RED      = '#EF233C'
YELLOW   = '#FFD166'
PALETTE  = [BLUE, PURPLE, PINK, CYAN, GREEN, YELLOW, RED, '#560BAD', '#3A0CA3']

PLOT_LAYOUT = dict(
    paper_bgcolor=CARD_BG,
    plot_bgcolor=CARD_BG,
    font=dict(color=TEXT, family='Inter, Segoe UI, sans-serif'),
    margin=dict(l=20, r=20, t=40, b=20),
    legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor=BORDER),
    xaxis=dict(gridcolor=BORDER, zerolinecolor=BORDER),
    yaxis=dict(gridcolor=BORDER, zerolinecolor=BORDER),
)

# ─── DROPDOWN OPTIONS ─────────────────────────────────────────
years      = ['All'] + sorted(df_raw['Year'].unique().tolist())
categories = ['All'] + sorted(df_raw['Product Category'].unique().tolist())
payments   = ['All'] + sorted(df_raw['Payment Method'].unique().tolist())

# ─── DASH APP ─────────────────────────────────────────────────
app = dash.Dash(
    __name__,
    title='E-Commerce Analytics | Professional Dashboard',
    suppress_callback_exceptions=True
)

# ─── LAYOUT HELPERS ───────────────────────────────────────────
def kpi_card(title, value, subtitle, color, icon):
    return html.Div([
        html.Div(icon, style={'fontSize': '24px', 'marginBottom': '4px'}),
        html.Div(value, style={
            'fontSize': '28px', 'fontWeight': '800',
            'color': color, 'letterSpacing': '-0.5px'
        }),
        html.Div(title, style={'fontSize': '12px', 'color': MUTED, 'marginTop': '4px'}),
        html.Div(subtitle, style={'fontSize': '10px', 'color': MUTED, 'marginTop': '2px', 'fontStyle': 'italic'}),
    ], style={
        'backgroundColor': CARD_BG,
        'border': f'1px solid {BORDER}',
        'borderTop': f'3px solid {color}',
        'borderRadius': '12px',
        'padding': '20px 16px',
        'textAlign': 'center',
        'flex': '1',
        'minWidth': '140px',
    })

def slicer(label, id_, options, value='All'):
    return html.Div([
        html.Label(label, style={'color': MUTED, 'fontSize': '11px', 'marginBottom': '4px', 'display': 'block'}),
        dcc.Dropdown(
            id=id_,
            options=[{'label': o, 'value': o} for o in options],
            value=value,
            clearable=False,
            style={'backgroundColor': CARD2_BG, 'color': '#000', 'border': f'1px solid {BORDER}',
                   'borderRadius': '8px', 'fontSize': '13px'},
        )
    ], style={'flex': '1', 'minWidth': '150px'})

def section_title(text):
    return html.H3(text, style={
        'color': TEXT, 'fontSize': '15px', 'fontWeight': '700',
        'margin': '0 0 12px 0', 'letterSpacing': '0.5px',
        'borderLeft': f'4px solid {BLUE}', 'paddingLeft': '10px'
    })

# ─── MAIN LAYOUT ──────────────────────────────────────────────
app.layout = html.Div([

    # ── TOP NAV BAR ───────────────────────────────────────────
    html.Div([
        html.Div([
            html.Span('📊', style={'fontSize': '22px'}),
            html.Span(' E-Commerce Analytics Dashboard',
                      style={'fontSize': '20px', 'fontWeight': '800', 'color': TEXT, 'marginLeft': '10px'}),
        ], style={'display': 'flex', 'alignItems': 'center'}),
        html.Div('Professional Data Analysis Report · 250K Transactions',
                 style={'color': MUTED, 'fontSize': '12px'}),
    ], style={
        'backgroundColor': CARD_BG,
        'borderBottom': f'1px solid {BORDER}',
        'padding': '14px 28px',
        'display': 'flex',
        'justifyContent': 'space-between',
        'alignItems': 'center',
    }),

    # ── PAGE TABS ─────────────────────────────────────────────
    html.Div([
        dcc.Tabs(id='tabs', value='overview', children=[
            dcc.Tab(label='📈 Executive Overview',  value='overview',
                    style={'color': MUTED, 'backgroundColor': BG, 'border': 'none', 'padding': '10px 24px'},
                    selected_style={'color': BLUE, 'backgroundColor': CARD_BG, 'border': f'2px solid {BLUE}',
                                    'borderBottom': 'none', 'fontWeight': '700', 'padding': '10px 24px'}),
            dcc.Tab(label='👥 Customer Intelligence', value='customers',
                    style={'color': MUTED, 'backgroundColor': BG, 'border': 'none', 'padding': '10px 24px'},
                    selected_style={'color': BLUE, 'backgroundColor': CARD_BG, 'border': f'2px solid {BLUE}',
                                    'borderBottom': 'none', 'fontWeight': '700', 'padding': '10px 24px'}),
            dcc.Tab(label='↩️ Returns & Operations', value='operations',
                    style={'color': MUTED, 'backgroundColor': BG, 'border': 'none', 'padding': '10px 24px'},
                    selected_style={'color': BLUE, 'backgroundColor': CARD_BG, 'border': f'2px solid {BLUE}',
                                    'borderBottom': 'none', 'fontWeight': '700', 'padding': '10px 24px'}),
            dcc.Tab(label='📋 Data Table', value='table',
                    style={'color': MUTED, 'backgroundColor': BG, 'border': 'none', 'padding': '10px 24px'},
                    selected_style={'color': BLUE, 'backgroundColor': CARD_BG, 'border': f'2px solid {BLUE}',
                                    'borderBottom': 'none', 'fontWeight': '700', 'padding': '10px 24px'}),
        ], style={'backgroundColor': BG, 'border': 'none'}),
    ]),

    # ── GLOBAL SLICERS ────────────────────────────────────────
    html.Div([
        html.Div('🔍 FILTERS:', style={'color': MUTED, 'fontSize': '11px', 'alignSelf': 'center', 'marginRight': '8px', 'fontWeight': '700'}),
        slicer('📅 Year', 'filter-year', years),
        slicer('📦 Category', 'filter-category', categories),
        slicer('💳 Payment', 'filter-payment', payments),
    ], style={
        'display': 'flex', 'gap': '16px', 'padding': '12px 24px',
        'backgroundColor': CARD2_BG, 'borderBottom': f'1px solid {BORDER}',
        'alignItems': 'flex-end', 'flexWrap': 'wrap',
    }),

    # ── PAGE CONTENT ──────────────────────────────────────────
    html.Div(id='page-content', style={'padding': '20px 24px', 'backgroundColor': BG, 'minHeight': '100vh'}),

], style={'backgroundColor': BG, 'fontFamily': 'Inter, Segoe UI, sans-serif', 'minHeight': '100vh'})


# ─── FILTER HELPER ────────────────────────────────────────────
def filter_df(year, category, payment):
    d = df_raw.copy()
    if year != 'All':      d = d[d['Year'] == year]
    if category != 'All':  d = d[d['Product Category'] == category]
    if payment != 'All':   d = d[d['Payment Method'] == payment]
    return d


# ═══════════════════════════════════════════════════════════════
# PAGE CALLBACK
# ═══════════════════════════════════════════════════════════════
@app.callback(
    Output('page-content', 'children'),
    Input('tabs', 'value'),
    Input('filter-year', 'value'),
    Input('filter-category', 'value'),
    Input('filter-payment', 'value'),
)
def render_page(tab, year, category, payment):
    d = filter_df(year, category, payment)

    if len(d) == 0:
        return html.Div("No data for selected filters.", style={'color': RED, 'padding': '40px', 'textAlign': 'center'})

    # ── KPIs ─────────────────────────────────────────────────
    total_rev   = d['Total Purchase Amount'].sum()
    total_ord   = len(d)
    uniq_cust   = d['Customer ID'].nunique()
    avg_basket  = d['Total Purchase Amount'].mean()
    ret_rate    = (d['Returns'] == 1).mean() * 100
    churn_rate  = d.groupby('Customer ID')['Churn'].first().mean() * 100

    kpis = html.Div([
        kpi_card('Total Revenue',    f"${total_rev/1e6:.1f}M", f"{total_ord:,} orders", GREEN,  '💰'),
        kpi_card('Unique Customers', f"{uniq_cust:,}",         'Customer base',         BLUE,   '👥'),
        kpi_card('Avg Basket Size',  f"${avg_basket:,.0f}",    'Per transaction',        CYAN,   '🧺'),
        kpi_card('Return Rate',      f"{ret_rate:.1f}%",        '⚠️ High — review',      RED,    '↩️'),
        kpi_card('Churn Rate',       f"{churn_rate:.1f}%",     'Customer retention',    PINK,   '📉'),
        kpi_card('Top Category',     d['Product Category'].value_counts().idxmax(),
                 'Best seller', YELLOW, '⭐'),
    ], style={'display': 'flex', 'gap': '14px', 'marginBottom': '20px', 'flexWrap': 'wrap'})

    # ══════════════════════════════════════════════════════════
    # TAB 1: EXECUTIVE OVERVIEW
    # ══════════════════════════════════════════════════════════
    if tab == 'overview':

        # Monthly trend
        month_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        monthly = d.groupby(['Month','Month_Name']).agg(
            Revenue=('Total Purchase Amount','sum'),
            Orders=('Total Purchase Amount','count')
        ).reset_index().sort_values('Month')
        monthly['Month_Name'] = pd.Categorical(monthly['Month_Name'], categories=month_order, ordered=True)
        monthly = monthly.sort_values('Month_Name')

        fig_trend = make_subplots(specs=[[{"secondary_y": True}]])
        fig_trend.add_trace(go.Scatter(
            x=monthly['Month_Name'], y=monthly['Revenue']/1e6,
            name='Revenue ($M)', fill='tozeroy', fillcolor=f'rgba(67,97,238,0.15)',
            line=dict(color=BLUE, width=3), marker=dict(size=8),
            hovertemplate='<b>%{x}</b><br>Revenue: $%{y:.2f}M<extra></extra>'
        ), secondary_y=False)
        fig_trend.add_trace(go.Scatter(
            x=monthly['Month_Name'], y=monthly['Orders'],
            name='# Orders', line=dict(color=PINK, width=2.5, dash='dot'),
            marker=dict(size=7, symbol='diamond'),
            hovertemplate='<b>%{x}</b><br>Orders: %{y:,}<extra></extra>'
        ), secondary_y=True)
        fig_trend.update_layout(title='Monthly Revenue & Order Volume Trend', **PLOT_LAYOUT)
        fig_trend.update_yaxes(title_text='Revenue ($M)', secondary_y=False, gridcolor=BORDER)
        fig_trend.update_yaxes(title_text='# Orders', secondary_y=True, gridcolor=BORDER)

        # Category revenue
        cat_rev = d.groupby('Product Category')['Total Purchase Amount'].sum().reset_index()
        cat_rev.columns = ['Category', 'Revenue']
        cat_rev = cat_rev.sort_values('Revenue', ascending=True)
        fig_cat = go.Figure(go.Bar(
            x=cat_rev['Revenue']/1e6, y=cat_rev['Category'], orientation='h',
            marker=dict(color=PALETTE[:len(cat_rev)], line=dict(width=0)),
            text=[f'${v/1e6:.1f}M' for v in cat_rev['Revenue']],
            textposition='outside', textfont=dict(color=TEXT, size=12),
            hovertemplate='<b>%{y}</b><br>Revenue: $%{x:.2f}M<extra></extra>'
        ))
        fig_cat.update_layout(title='Revenue by Product Category', xaxis_title='Revenue ($M)', **PLOT_LAYOUT)

        # Payment method donut
        pay_rev = d.groupby('Payment Method')['Total Purchase Amount'].sum().reset_index()
        fig_pay = go.Figure(go.Pie(
            labels=pay_rev['Payment Method'], values=pay_rev['Total Purchase Amount'],
            hole=0.55, marker=dict(colors=PALETTE, line=dict(color=BG, width=3)),
            textfont=dict(color=TEXT, size=12),
            hovertemplate='<b>%{label}</b><br>Revenue: $%{value:,.0f}<br>Share: %{percent}<extra></extra>'
        ))
        fig_pay.update_layout(title='Revenue by Payment Method', **PLOT_LAYOUT,
                              legend=dict(orientation='v', x=1, y=0.5))

        # Quarterly trend
        quarterly = d.groupby(['Year','Quarter'])['Total Purchase Amount'].sum().reset_index()
        fig_qtr = px.bar(quarterly, x='Quarter', y='Total Purchase Amount', color='Year',
                         barmode='group', color_discrete_sequence=PALETTE,
                         labels={'Total Purchase Amount': 'Revenue ($)'},
                         title='Quarterly Revenue by Year',
                         hover_data={'Total Purchase Amount': ':,.0f'})
        fig_qtr.update_layout(**PLOT_LAYOUT)

        return html.Div([
            kpis,
            html.Div([
                html.Div([section_title('📈 Monthly Sales Trend'),
                          dcc.Graph(figure=fig_trend, config={'displayModeBar': False})],
                         style={'flex': '2', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('📦 Category Revenue'),
                          dcc.Graph(figure=fig_cat, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ], style={'display': 'flex', 'gap': '16px', 'marginBottom': '16px'}),
            html.Div([
                html.Div([section_title('💳 Payment Method Share'),
                          dcc.Graph(figure=fig_pay, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('📊 Quarterly Revenue Comparison'),
                          dcc.Graph(figure=fig_qtr, config={'displayModeBar': False})],
                         style={'flex': '2', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ], style={'display': 'flex', 'gap': '16px'}),
        ])

    # ══════════════════════════════════════════════════════════
    # TAB 2: CUSTOMER INTELLIGENCE
    # ══════════════════════════════════════════════════════════
    elif tab == 'customers':

        # Age group avg basket
        age_stats = d.groupby('Age_Group', observed=True).agg(
            Avg_Amount=('Total Purchase Amount','mean'),
            Total_Revenue=('Total Purchase Amount','sum'),
            Orders=('Total Purchase Amount','count')
        ).reset_index()

        fig_age = go.Figure(go.Bar(
            x=age_stats['Age_Group'].astype(str), y=age_stats['Avg_Amount'],
            marker=dict(color=PALETTE[:len(age_stats)], line=dict(width=0)),
            text=[f'${v:,.0f}' for v in age_stats['Avg_Amount']],
            textposition='outside', textfont=dict(color=TEXT),
            hovertemplate='<b>Age %{x}</b><br>Avg Basket: $%{y:,.2f}<extra></extra>'
        ))
        fig_age.update_layout(title='Avg Basket Size by Age Group',
                              yaxis_title='Avg Purchase Amount ($)', **PLOT_LAYOUT)

        # Churn pie
        cust_df = d.groupby('Customer ID')['Churn'].first().reset_index()
        churn_counts = cust_df['Churn'].value_counts()
        fig_churn_pie = go.Figure(go.Pie(
            labels=['Retained', 'Churned'],
            values=[churn_counts.get(0, 0), churn_counts.get(1, 0)],
            hole=0.6,
            marker=dict(colors=[GREEN, RED], line=dict(color=BG, width=3)),
            textfont=dict(color=TEXT, size=14),
            hovertemplate='<b>%{label}</b><br>Count: %{value:,}<br>%{percent}<extra></extra>'
        ))
        fig_churn_pie.update_layout(title='Customer Churn Rate', **PLOT_LAYOUT,
                                    annotations=[dict(text=f"{churn_rate:.1f}%<br>Churned",
                                                      x=0.5, y=0.5, font_size=16,
                                                      font_color=RED, showarrow=False)])

        # Churn by age
        churn_age = d.groupby(['Customer ID', 'Age_Group'], observed=True)['Churn'].first().reset_index()
        churn_by_age = churn_age.groupby('Age_Group', observed=True)['Churn'].mean() * 100
        fig_churn_age = go.Figure(go.Bar(
            x=churn_by_age.index.astype(str), y=churn_by_age.values,
            marker=dict(color=[RED if v > churn_rate else BLUE for v in churn_by_age.values],
                        line=dict(width=0)),
            text=[f'{v:.1f}%' for v in churn_by_age.values],
            textposition='outside', textfont=dict(color=TEXT),
            hovertemplate='<b>Age %{x}</b><br>Churn Rate: %{y:.2f}%<extra></extra>'
        ))
        fig_churn_age.add_hline(y=churn_rate, line_dash='dash', line_color=YELLOW,
                                annotation_text=f'Avg {churn_rate:.1f}%',
                                annotation_font_color=YELLOW)
        fig_churn_age.update_layout(title='Churn Rate by Age Group',
                                    yaxis_title='Churn Rate (%)', **PLOT_LAYOUT)

        # Category heatmap by age
        cat_age = d.groupby(['Age_Group', 'Product Category'], observed=True)['Total Purchase Amount'].sum().reset_index()
        cat_pivot = cat_age.pivot(index='Age_Group', columns='Product Category', values='Total Purchase Amount').fillna(0)
        fig_heat = go.Figure(go.Heatmap(
            z=cat_pivot.values,
            x=cat_pivot.columns.tolist(),
            y=[str(i) for i in cat_pivot.index.tolist()],
            colorscale=[[0, CARD_BG], [0.5, PURPLE], [1, CYAN]],
            text=[[f'${v/1e6:.1f}M' for v in row] for row in cat_pivot.values],
            texttemplate='%{text}', textfont_color=TEXT,
            hovertemplate='Age: %{y}<br>Category: %{x}<br>Revenue: %{text}<extra></extra>'
        ))
        fig_heat.update_layout(title='Revenue Heatmap: Age Group × Category', **PLOT_LAYOUT)

        # CLV histogram
        clv = d.groupby('Customer ID')['Total Purchase Amount'].sum().reset_index()
        clv.columns = ['Customer ID', 'CLV']
        fig_clv = go.Figure(go.Histogram(
            x=clv['CLV'], nbinsx=50,
            marker=dict(color=BLUE, line=dict(color=BG, width=0.5)),
            hovertemplate='CLV: $%{x:,.0f}<br>Count: %{y}<extra></extra>'
        ))
        fig_clv.add_vline(x=clv['CLV'].mean(), line_dash='dash', line_color=YELLOW,
                          annotation_text=f"Mean ${clv['CLV'].mean():,.0f}",
                          annotation_font_color=YELLOW)
        fig_clv.update_layout(title='Customer Lifetime Value Distribution',
                              xaxis_title='Total Lifetime Spend ($)',
                              yaxis_title='# Customers', **PLOT_LAYOUT)

        return html.Div([
            kpis,
            html.Div([
                html.Div([section_title('🧺 Avg Basket by Age Group'),
                          dcc.Graph(figure=fig_age, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('📉 Churn Overview'),
                          dcc.Graph(figure=fig_churn_pie, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('⚠️ Churn by Age Group'),
                          dcc.Graph(figure=fig_churn_age, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ], style={'display': 'flex', 'gap': '16px', 'marginBottom': '16px'}),
            html.Div([
                html.Div([section_title('🗺️ Revenue Heatmap: Age × Category'),
                          dcc.Graph(figure=fig_heat, config={'displayModeBar': False})],
                         style={'flex': '2', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('💎 CLV Distribution'),
                          dcc.Graph(figure=fig_clv, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ], style={'display': 'flex', 'gap': '16px'}),
        ])

    # ══════════════════════════════════════════════════════════
    # TAB 3: RETURNS & OPERATIONS
    # ══════════════════════════════════════════════════════════
    elif tab == 'operations':

        # Returns by category
        ret_cat = d.groupby('Product Category').agg(
            Total=('Returns','count'),
            Returned=('Returns', lambda x: (x == 1).sum())
        ).reset_index()
        ret_cat['Not_Returned'] = ret_cat['Total'] - ret_cat['Returned']
        ret_cat['Return_Rate']  = (ret_cat['Returned'] / ret_cat['Total'] * 100).round(2)
        ret_cat = ret_cat.sort_values('Return_Rate', ascending=False)

        fig_ret_stacked = go.Figure([
            go.Bar(name='Returned', x=ret_cat['Product Category'], y=ret_cat['Returned'],
                   marker_color=RED, hovertemplate='<b>%{x}</b><br>Returned: %{y:,}<extra></extra>'),
            go.Bar(name='Not Returned', x=ret_cat['Product Category'], y=ret_cat['Not_Returned'],
                   marker_color=GREEN, hovertemplate='<b>%{x}</b><br>Not Returned: %{y:,}<extra></extra>'),
        ])
        fig_ret_stacked.update_layout(barmode='stack', title='Returns vs Non-Returns by Category',
                                      yaxis_title='# Orders', **PLOT_LAYOUT)

        fig_ret_rate = go.Figure(go.Bar(
            x=ret_cat['Product Category'], y=ret_cat['Return_Rate'],
            marker=dict(color=[RED if v > ret_rate else BLUE for v in ret_cat['Return_Rate']],
                        line=dict(width=0)),
            text=[f'{v:.1f}%' for v in ret_cat['Return_Rate']],
            textposition='outside', textfont=dict(color=TEXT),
            hovertemplate='<b>%{x}</b><br>Return Rate: %{y:.2f}%<extra></extra>'
        ))
        fig_ret_rate.add_hline(y=ret_rate, line_dash='dash', line_color=YELLOW,
                               annotation_text=f'Avg {ret_rate:.1f}%',
                               annotation_font_color=YELLOW)
        fig_ret_rate.update_layout(title='Return Rate by Category (%)',
                                   yaxis_title='Return Rate (%)', **PLOT_LAYOUT)

        # Returns by payment method
        ret_pay = d.groupby('Payment Method').agg(
            Total=('Returns','count'),
            Returned=('Returns', lambda x: (x == 1).sum())
        ).reset_index()
        ret_pay['Return_Rate'] = (ret_pay['Returned'] / ret_pay['Total'] * 100).round(2)
        ret_pay = ret_pay.sort_values('Return_Rate', ascending=True)

        fig_ret_pay = go.Figure(go.Bar(
            x=ret_pay['Return_Rate'], y=ret_pay['Payment Method'], orientation='h',
            marker=dict(color=[RED if v > ret_rate else BLUE for v in ret_pay['Return_Rate']],
                        line=dict(width=0)),
            text=[f'{v:.1f}%' for v in ret_pay['Return_Rate']],
            textposition='outside', textfont=dict(color=TEXT),
            hovertemplate='<b>%{y}</b><br>Return Rate: %{x:.2f}%<extra></extra>'
        ))
        fig_ret_pay.add_vline(x=ret_rate, line_dash='dash', line_color=YELLOW,
                              annotation_text=f'Avg {ret_rate:.1f}%',
                              annotation_font_color=YELLOW)
        fig_ret_pay.update_layout(title='Return Rate by Payment Method',
                                  xaxis_title='Return Rate (%)', **PLOT_LAYOUT)

        # Purchase amount distribution
        fig_dist = go.Figure()
        for cat, color in zip(d['Product Category'].unique(), PALETTE):
            subset = d[d['Product Category'] == cat]['Total Purchase Amount']
            fig_dist.add_trace(go.Box(
                y=subset, name=cat, marker_color=color,
                boxmean=True,
                hovertemplate=f'<b>{cat}</b><br>Amount: $%{{y:,.0f}}<extra></extra>'
            ))
        fig_dist.update_layout(title='Purchase Amount Distribution by Category',
                               yaxis_title='Total Purchase Amount ($)', **PLOT_LAYOUT)

        # Monthly returns trend
        monthly_ret = d.groupby(['Month','Month_Name']).agg(
            Total=('Returns','count'),
            Returned=('Returns', lambda x: (x == 1).sum())
        ).reset_index().sort_values('Month')
        monthly_ret['Return_Rate'] = (monthly_ret['Returned'] / monthly_ret['Total'] * 100).round(2)

        fig_ret_trend = go.Figure(go.Scatter(
            x=monthly_ret['Month_Name'], y=monthly_ret['Return_Rate'],
            fill='tozeroy', fillcolor=f'rgba(239,35,60,0.1)',
            line=dict(color=RED, width=3), marker=dict(size=8),
            text=[f'{v:.1f}%' for v in monthly_ret['Return_Rate']],
            hovertemplate='<b>%{x}</b><br>Return Rate: %{y:.2f}%<extra></extra>'
        ))
        fig_ret_trend.add_hline(y=ret_rate, line_dash='dash', line_color=YELLOW,
                                annotation_text=f'Avg {ret_rate:.1f}%',
                                annotation_font_color=YELLOW)
        fig_ret_trend.update_layout(title='Monthly Return Rate Trend',
                                    yaxis_title='Return Rate (%)', **PLOT_LAYOUT)

        return html.Div([
            kpis,
            html.Div([
                html.Div([section_title('📊 Returns vs Non-Returns'),
                          dcc.Graph(figure=fig_ret_stacked, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('📉 Return Rate by Category'),
                          dcc.Graph(figure=fig_ret_rate, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ], style={'display': 'flex', 'gap': '16px', 'marginBottom': '16px'}),
            html.Div([
                html.Div([section_title('💳 Returns by Payment Method'),
                          dcc.Graph(figure=fig_ret_pay, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
                html.Div([section_title('📦 Purchase Distribution by Category'),
                          dcc.Graph(figure=fig_dist, config={'displayModeBar': False})],
                         style={'flex': '1', 'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ], style={'display': 'flex', 'gap': '16px', 'marginBottom': '16px'}),
            html.Div([
                html.Div([section_title('📅 Monthly Return Rate Trend'),
                          dcc.Graph(figure=fig_ret_trend, config={'displayModeBar': False})],
                         style={'backgroundColor': CARD_BG, 'borderRadius': '12px',
                                'padding': '16px', 'border': f'1px solid {BORDER}'}),
            ]),
        ])

    # ══════════════════════════════════════════════════════════
    # TAB 4: DATA TABLE
    # ══════════════════════════════════════════════════════════
    elif tab == 'table':
        display_cols = ['Customer ID', 'Customer Name', 'Purchase Date', 'Product Category',
                        'Total Purchase Amount', 'Quantity', 'Payment Method',
                        'Customer Age', 'Age_Group', 'Returns', 'Churn']
        display_cols = [c for c in display_cols if c in d.columns]
        sample = d[display_cols].head(500).copy()
        sample['Purchase Date'] = sample['Purchase Date'].astype(str)
        sample['Age_Group'] = sample['Age_Group'].astype(str)

        return html.Div([
            kpis,
            html.Div([
                section_title(f'📋 Transaction Data (showing 500 of {len(d):,} filtered records)'),
                dash_table.DataTable(
                    data=sample.to_dict('records'),
                    columns=[{'name': c, 'id': c} for c in sample.columns],
                    page_size=20,
                    sort_action='native',
                    filter_action='native',
                    style_table={'overflowX': 'auto'},
                    style_cell={
                        'backgroundColor': CARD_BG, 'color': TEXT,
                        'border': f'1px solid {BORDER}', 'padding': '8px 12px',
                        'fontFamily': 'Inter, sans-serif', 'fontSize': '12px',
                        'textAlign': 'left', 'maxWidth': '200px',
                        'overflow': 'hidden', 'textOverflow': 'ellipsis',
                    },
                    style_header={
                        'backgroundColor': CARD2_BG, 'color': CYAN,
                        'fontWeight': '700', 'border': f'1px solid {BORDER}',
                        'fontSize': '12px',
                    },
                    style_data_conditional=[
                        {'if': {'row_index': 'odd'}, 'backgroundColor': CARD2_BG},
                        {'if': {'filter_query': '{Returns} = 1', 'column_id': 'Returns'},
                         'color': RED, 'fontWeight': 'bold'},
                        {'if': {'filter_query': '{Churn} = 1', 'column_id': 'Churn'},
                         'color': RED, 'fontWeight': 'bold'},
                    ],
                    style_filter={'backgroundColor': BG, 'color': TEXT, 'border': f'1px solid {BORDER}'},
                )
            ], style={'backgroundColor': CARD_BG, 'borderRadius': '12px',
                      'padding': '20px', 'border': f'1px solid {BORDER}'}),
        ])

    return html.Div("Select a tab above.", style={'color': MUTED, 'padding': '40px'})


# ─── RUN ──────────────────────────────────────────────────────
if __name__ == '__main__':
    print("\n[>>] Dashboard starting...")
    print("[>>] Open your browser at: http://127.0.0.1:8050")
    print("[!!] Press Ctrl+C to stop\n")
    app.run(debug=False, port=8050)
