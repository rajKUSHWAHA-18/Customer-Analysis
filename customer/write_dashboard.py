
# This script generates the live_dashboard.html file
html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>E-Commerce Analytics Dashboard</title>
  <meta name="description" content="Live interactive e-commerce analytics dashboard with real-time filtering across revenue, churn, returns, customers and product categories."/>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet"/>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
  <style>
    :root {
      --bg:#080813;--surface:#0f0f1e;--card:#131326;--card2:#1a1a35;
      --border:#252545;--border2:#2e2e5a;--text:#e8e8f0;--muted:#7070a0;
      --blue:#4361ee;--blue-glow:rgba(67,97,238,0.35);--purple:#7209b7;
      --pink:#f72585;--cyan:#4cc9f0;--green:#06d6a0;--red:#ef233c;
      --yellow:#ffd166;--orange:#fb8500;
      --grad1:linear-gradient(135deg,#4361ee,#7209b7);
    }
    *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
    body{background:var(--bg);color:var(--text);font-family:'Inter',sans-serif;font-size:13px;min-height:100vh;overflow-x:hidden}
    ::-webkit-scrollbar{width:6px;height:6px}
    ::-webkit-scrollbar-track{background:var(--surface)}
    ::-webkit-scrollbar-thumb{background:var(--border2);border-radius:4px}

    /* HEADER */
    .header{background:var(--surface);border-bottom:1px solid var(--border);padding:0 24px;display:flex;align-items:center;justify-content:space-between;height:56px;position:sticky;top:0;z-index:100;backdrop-filter:blur(12px)}
    .header-brand{display:flex;align-items:center;gap:10px}
    .header-logo{width:32px;height:32px;background:var(--grad1);border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:16px}
    .header-title{font-size:15px;font-weight:700;background:var(--grad1);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
    .header-sub{font-size:11px;color:var(--muted)}
    .header-meta{display:flex;align-items:center;gap:16px}
    .live-badge{display:flex;align-items:center;gap:5px;background:rgba(6,214,160,0.12);border:1px solid rgba(6,214,160,0.3);border-radius:20px;padding:3px 10px;font-size:11px;color:var(--green);font-weight:600}
    .live-dot{width:6px;height:6px;background:var(--green);border-radius:50%;animation:pulse 1.6s ease-in-out infinite}
    @keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.5;transform:scale(.8)}}
    .header-stats{display:flex;gap:20px}
    .header-stat{text-align:right}
    .header-stat-val{font-size:14px;font-weight:700;color:var(--cyan)}
    .header-stat-lbl{font-size:10px;color:var(--muted)}

    /* MAIN */
    .main{padding:16px 20px 32px}

    /* FILTER BAR */
    .filter-bar{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:14px 18px;display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;margin-bottom:16px}
    .filter-group{display:flex;flex-direction:column;gap:5px;min-width:110px}
    .filter-label{font-size:10px;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:.6px}
    .filter-select{background:var(--card2);color:var(--text);border:1px solid var(--border2);border-radius:8px;padding:7px 28px 7px 10px;font-size:12px;font-family:'Inter',sans-serif;cursor:pointer;outline:none;appearance:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' fill='%237070a0'%3E%3Cpath d='M0 0l5 6 5-6z'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 9px center;transition:border-color .2s,box-shadow .2s}
    .filter-select:hover{border-color:var(--blue)}
    .filter-select:focus{border-color:var(--blue);box-shadow:0 0 0 3px var(--blue-glow)}
    .filter-select option{background:var(--card2)}
    .btn-reset{background:rgba(239,35,60,.12);border:1px solid rgba(239,35,60,.3);color:var(--red);border-radius:8px;padding:7px 14px;font-size:12px;font-weight:600;font-family:'Inter',sans-serif;cursor:pointer;transition:all .2s;align-self:flex-end}
    .btn-reset:hover{background:rgba(239,35,60,.22);transform:translateY(-1px)}
    .filter-results{margin-left:auto;align-self:flex-end;font-size:11px;color:var(--muted);white-space:nowrap}
    .filter-results span{color:var(--cyan);font-weight:700}

    /* KPI CARDS */
    .kpi-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-bottom:16px}
    @media(max-width:1200px){.kpi-grid{grid-template-columns:repeat(3,1fr)}}
    @media(max-width:700px){.kpi-grid{grid-template-columns:repeat(2,1fr)}}
    .kpi-card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px 14px;position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s;cursor:default}
    .kpi-card:hover{transform:translateY(-3px);box-shadow:0 8px 32px rgba(0,0,0,.4)}
    .kpi-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:var(--accent,var(--blue))}
    .kpi-card::after{content:'';position:absolute;top:-30px;right:-20px;width:80px;height:80px;background:var(--accent,var(--blue));opacity:.06;border-radius:50%}
    .kpi-icon{font-size:18px;margin-bottom:8px}
    .kpi-val{font-size:22px;font-weight:800;color:var(--accent,var(--blue));letter-spacing:-.5px;line-height:1}
    .kpi-title{font-size:11px;color:var(--muted);margin-top:5px;font-weight:500}
    .kpi-sub{font-size:10px;color:var(--muted);margin-top:3px;font-style:italic}
    .kpi-delta{position:absolute;bottom:10px;right:12px;font-size:10px;font-weight:700;padding:2px 6px;border-radius:4px}
    .delta-pos{background:rgba(6,214,160,.15);color:var(--green)}
    .delta-neg{background:rgba(239,35,60,.15);color:var(--red)}

    /* CHARTS GRID */
    .charts-grid{display:grid;gap:14px;margin-bottom:14px}
    .row-3col{grid-template-columns:2fr 1fr 1fr}
    .row-3eq{grid-template-columns:1fr 1fr 1fr}
    .row-2eq{grid-template-columns:1fr 1fr}
    @media(max-width:1100px){.row-3col,.row-3eq{grid-template-columns:1fr 1fr}}
    @media(max-width:700px){.row-3col,.row-3eq,.row-2eq{grid-template-columns:1fr}}

    .chart-card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px;position:relative;overflow:hidden;transition:box-shadow .2s}
    .chart-card:hover{box-shadow:0 4px 24px rgba(0,0,0,.35)}
    .chart-header{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:12px}
    .chart-title{font-size:13px;font-weight:700;color:var(--text)}
    .chart-subtitle{font-size:10px;color:var(--muted);margin-top:2px}
    .chart-badge{font-size:10px;padding:2px 8px;border-radius:6px;font-weight:600;background:rgba(67,97,238,.15);color:var(--blue);white-space:nowrap}

    /* SECTION TITLES */
    .section-title{font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:1px;margin-bottom:10px;display:flex;align-items:center;gap:8px}
    .section-title::after{content:'';flex:1;height:1px;background:var(--border)}

    /* PROGRESS BARS */
    .progress-list{display:flex;flex-direction:column;gap:10px}
    .progress-label{display:flex;justify-content:space-between;margin-bottom:5px;font-size:12px}
    .progress-name{color:var(--text);font-weight:500}
    .progress-val{color:var(--muted)}
    .progress-bar{height:5px;background:var(--border2);border-radius:3px;overflow:hidden}
    .progress-fill{height:100%;border-radius:3px;transition:width .8s cubic-bezier(.4,0,.2,1)}

    /* TABLE */
    .table-section{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px;margin-top:14px}
    .table-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;flex-wrap:wrap;gap:10px}
    .table-search{background:var(--card2);border:1px solid var(--border2);border-radius:8px;padding:6px 12px 6px 32px;color:var(--text);font-size:12px;font-family:'Inter',sans-serif;outline:none;width:220px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='14' fill='none' viewBox='0 0 24 24'%3E%3Ccircle cx='11' cy='11' r='6' stroke='%237070a0' stroke-width='2'/%3E%3Cpath d='M21 21l-4-4' stroke='%237070a0' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:10px center;transition:border-color .2s}
    .table-search:focus{border-color:var(--blue)}
    .table-wrap{overflow-x:auto}
    table{width:100%;border-collapse:collapse;font-size:12px}
    thead tr{border-bottom:1px solid var(--border2)}
    th{padding:9px 10px;text-align:left;font-weight:600;color:var(--muted);font-size:10px;text-transform:uppercase;letter-spacing:.5px;cursor:pointer;user-select:none;white-space:nowrap;transition:color .2s}
    th:hover{color:var(--cyan)}
    th .si{margin-left:3px;opacity:.5;font-size:9px}
    th.sa .si::after{content:'▲';opacity:1;color:var(--cyan)}
    th.sd .si::after{content:'▼';opacity:1;color:var(--cyan)}
    th:not(.sa):not(.sd) .si::after{content:'⇅'}
    tbody tr{border-bottom:1px solid rgba(37,37,69,.5);transition:background .15s}
    tbody tr:hover{background:rgba(67,97,238,.07)}
    td{padding:7px 10px;color:var(--text);white-space:nowrap}
    .badge{padding:2px 7px;border-radius:5px;font-size:10px;font-weight:600}
    .be{background:rgba(67,97,238,.2);color:var(--blue)}
    .bc{background:rgba(247,37,133,.2);color:var(--pink)}
    .bh{background:rgba(255,209,102,.2);color:var(--yellow)}
    .bb{background:rgba(76,201,240,.2);color:var(--cyan)}
    .bcc{background:rgba(6,214,160,.15);color:var(--green)}
    .bpp{background:rgba(67,97,238,.15);color:var(--blue)}
    .bca{background:rgba(255,209,102,.15);color:var(--yellow)}
    .bcr{background:rgba(247,37,133,.15);color:var(--pink)}
    .byes{background:rgba(239,35,60,.15);color:var(--red)}
    .bno{background:rgba(6,214,160,.1);color:var(--green)}

    .table-footer{display:flex;align-items:center;justify-content:space-between;margin-top:12px;flex-wrap:wrap;gap:8px}
    .table-info{font-size:11px;color:var(--muted)}
    .pagination{display:flex;gap:4px}
    .page-btn{width:28px;height:28px;border:1px solid var(--border2);background:var(--card2);color:var(--muted);border-radius:6px;cursor:pointer;font-size:11px;font-family:'Inter',sans-serif;display:flex;align-items:center;justify-content:center;transition:all .15s}
    .page-btn:hover{border-color:var(--blue);color:var(--blue)}
    .page-btn.active{background:var(--blue);border-color:var(--blue);color:#fff}
    .page-btn:disabled{opacity:.4;cursor:default;pointer-events:none}

    /* MINI TABLE */
    .mini-table{width:100%;border-collapse:collapse;font-size:12px}
    .mini-table th{padding:6px 8px;color:var(--muted);font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:.5px;border-bottom:1px solid var(--border)}
    .mini-table td{padding:7px 8px;border-bottom:1px solid rgba(37,37,69,.4)}
    .mini-table tr:hover td{background:rgba(67,97,238,.06)}
    .rank{width:22px;height:22px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:10px;font-weight:700}
    .r1{background:rgba(255,209,102,.25);color:var(--yellow)}
    .r2{background:rgba(192,192,192,.2);color:#c0c0c0}
    .r3{background:rgba(205,127,50,.2);color:#cd7f32}
    .rn{background:var(--border);color:var(--muted)}

    /* ANIMATIONS */
    @keyframes fadeUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
    .kpi-card,.chart-card,.table-section{animation:fadeUp .4s ease both}
  </style>
</head>
<body>

<header class="header">
  <div class="header-brand">
    <div class="header-logo">🛒</div>
    <div>
      <div class="header-title">E-Commerce Analytics</div>
      <div class="header-sub">Live Intelligence Dashboard &middot; 250K Records</div>
    </div>
  </div>
  <div class="header-meta">
    <div class="live-badge"><div class="live-dot"></div> LIVE</div>
    <div class="header-stats">
      <div class="header-stat">
        <div class="header-stat-val" id="hdr-rev">$681.3M</div>
        <div class="header-stat-lbl">Total Revenue</div>
      </div>
      <div class="header-stat">
        <div class="header-stat-val" id="hdr-cust">10K</div>
        <div class="header-stat-lbl">Customers</div>
      </div>
    </div>
  </div>
</header>

<main class="main">

  <!-- FILTERS -->
  <div class="filter-bar">
    <div class="filter-group">
      <span class="filter-label">&#128197; Year</span>
      <select class="filter-select" id="f-year">
        <option value="All">All Years</option>
        <option value="2020">2020</option>
        <option value="2021">2021</option>
        <option value="2022">2022</option>
        <option value="2023">2023</option>
      </select>
    </div>
    <div class="filter-group">
      <span class="filter-label">&#128230; Category</span>
      <select class="filter-select" id="f-cat">
        <option value="All">All Categories</option>
        <option value="Books">Books</option>
        <option value="Clothing">Clothing</option>
        <option value="Electronics">Electronics</option>
        <option value="Home">Home</option>
      </select>
    </div>
    <div class="filter-group">
      <span class="filter-label">&#128179; Payment</span>
      <select class="filter-select" id="f-pay">
        <option value="All">All Methods</option>
        <option value="Cash">Cash</option>
        <option value="Credit Card">Credit Card</option>
        <option value="Crypto">Crypto</option>
        <option value="PayPal">PayPal</option>
      </select>
    </div>
    <div class="filter-group">
      <span class="filter-label">Gender</span>
      <select class="filter-select" id="f-gen">
        <option value="All">All Genders</option>
        <option value="Female">Female</option>
        <option value="Male">Male</option>
      </select>
    </div>
    <div class="filter-group">
      <span class="filter-label">&#128202; Quarter</span>
      <select class="filter-select" id="f-qtr">
        <option value="All">All Quarters</option>
        <option value="Q1">Q1 (Jan-Mar)</option>
        <option value="Q2">Q2 (Apr-Jun)</option>
        <option value="Q3">Q3 (Jul-Sep)</option>
        <option value="Q4">Q4 (Oct-Dec)</option>
      </select>
    </div>
    <div class="filter-group">
      <span class="filter-label">&#128260; Returns</span>
      <select class="filter-select" id="f-ret">
        <option value="All">All</option>
        <option value="1">Returned</option>
        <option value="0">No Return</option>
      </select>
    </div>
    <div class="filter-group">
      <span class="filter-label">&#128201; Churn</span>
      <select class="filter-select" id="f-churn">
        <option value="All">All</option>
        <option value="1">Churned</option>
        <option value="0">Active</option>
      </select>
    </div>
    <button class="btn-reset" onclick="resetFilters()">&#8635; Reset All</button>
    <div class="filter-results">Showing <span id="fc">20</span> of <span id="ft">250,000</span> records</div>
  </div>

  <!-- KPI CARDS -->
  <div class="kpi-grid">
    <div class="kpi-card" style="--accent:var(--blue)">
      <div class="kpi-icon">&#128176;</div>
      <div class="kpi-val" id="kv-rev">$681.3M</div>
      <div class="kpi-title">Total Revenue</div>
      <div class="kpi-sub">All transactions</div>
      <div class="kpi-delta delta-pos">&#8593; YoY</div>
    </div>
    <div class="kpi-card" style="--accent:var(--cyan)">
      <div class="kpi-icon">&#128717;</div>
      <div class="kpi-val" id="kv-ord">250K</div>
      <div class="kpi-title">Total Orders</div>
      <div class="kpi-sub">All purchases</div>
      <div class="kpi-delta delta-pos">&#8593; steady</div>
    </div>
    <div class="kpi-card" style="--accent:var(--green)">
      <div class="kpi-icon">&#128101;</div>
      <div class="kpi-val" id="kv-cust">10K</div>
      <div class="kpi-title">Unique Customers</div>
      <div class="kpi-sub">Distinct customer IDs</div>
    </div>
    <div class="kpi-card" style="--accent:var(--yellow)">
      <div class="kpi-icon">&#129534;</div>
      <div class="kpi-val" id="kv-aov">$2,725</div>
      <div class="kpi-title">Avg Order Value</div>
      <div class="kpi-sub">Per transaction</div>
    </div>
    <div class="kpi-card" style="--accent:var(--red)">
      <div class="kpi-icon">&#8617;</div>
      <div class="kpi-val" id="kv-ret">40.1%</div>
      <div class="kpi-title">Return Rate</div>
      <div class="kpi-sub">% items returned</div>
      <div class="kpi-delta delta-neg">&#9888; Monitor</div>
    </div>
    <div class="kpi-card" style="--accent:var(--pink)">
      <div class="kpi-icon">&#128201;</div>
      <div class="kpi-val" id="kv-churn">19.9%</div>
      <div class="kpi-title">Churn Rate</div>
      <div class="kpi-sub">Customer churn</div>
      <div class="kpi-delta delta-neg">&#9888; Action needed</div>
    </div>
  </div>

  <!-- ROW 1: Revenue / Category / Quarterly -->
  <div class="section-title">&#128200; Revenue Trends</div>
  <div class="charts-grid row-3col">
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Monthly Revenue Trend</div><div class="chart-subtitle">Revenue over time by year</div></div>
        <div class="chart-badge" id="rev-badge">All Years</div>
      </div>
      <div style="position:relative;height:200px"><canvas id="c-rev"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Category Revenue</div><div class="chart-subtitle">Split by product type</div></div>
      </div>
      <div style="position:relative;height:200px"><canvas id="c-cat"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Quarterly Performance</div><div class="chart-subtitle">Revenue by quarter</div></div>
      </div>
      <div style="position:relative;height:200px"><canvas id="c-qtr"></canvas></div>
    </div>
  </div>

  <!-- ROW 2: Payment / Age / Gender -->
  <div class="section-title">&#128101; Customer Insights</div>
  <div class="charts-grid row-3eq">
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Payment Methods</div><div class="chart-subtitle">Revenue by payment type</div></div>
      </div>
      <div style="position:relative;height:200px"><canvas id="c-pay"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Age Group Distribution</div><div class="chart-subtitle">Orders &amp; revenue by age</div></div>
      </div>
      <div style="position:relative;height:200px"><canvas id="c-age"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Gender Split</div><div class="chart-subtitle">Revenue by gender</div></div>
      </div>
      <div style="position:relative;height:200px"><canvas id="c-gen"></canvas></div>
    </div>
  </div>

  <!-- ROW 3: Churn bars + Top Customers -->
  <div class="section-title">&#9888;&#65039; Risk &amp; Top Performers</div>
  <div class="charts-grid row-2eq">
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Churn Rate by Category</div><div class="chart-subtitle">% of customers churned per category</div></div>
        <div class="chart-badge">Risk</div>
      </div>
      <div class="progress-list" id="churn-bars" style="margin-top:8px"></div>
    </div>
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Top Customers by Spend</div><div class="chart-subtitle">Highest lifetime value</div></div>
        <div class="chart-badge">Top 10</div>
      </div>
      <div style="overflow:auto;max-height:230px">
        <table class="mini-table">
          <thead><tr><th>#</th><th>Name</th><th>Spend</th><th>Orders</th><th>Status</th></tr></thead>
          <tbody id="top-cust-body"></tbody>
        </table>
      </div>
    </div>
  </div>

  <!-- DATA TABLE -->
  <div class="section-title">&#128203; Transaction Records</div>
  <div class="table-section">
    <div class="table-header">
      <div>
        <div class="chart-title">Transaction Records</div>
        <div class="chart-subtitle">Top 500 records by purchase amount &mdash; sortable &amp; searchable</div>
      </div>
      <input type="text" class="table-search" id="tbl-search" placeholder="Search name, category, ID&hellip;" oninput="renderTable()"/>
    </div>
    <div class="table-wrap">
      <table id="main-tbl">
        <thead>
          <tr>
            <th onclick="sortTbl('Customer_ID')">ID<span class="si"></span></th>
            <th onclick="sortTbl('Customer_Name')">Name<span class="si"></span></th>
            <th onclick="sortTbl('Purchase_Date')">Date<span class="si"></span></th>
            <th onclick="sortTbl('Product_Category')">Category<span class="si"></span></th>
            <th onclick="sortTbl('Total_Purchase_Amount')">Amount<span class="si"></span></th>
            <th onclick="sortTbl('Quantity')">Qty<span class="si"></span></th>
            <th onclick="sortTbl('Payment_Method')">Payment<span class="si"></span></th>
            <th onclick="sortTbl('Customer_Age')">Age<span class="si"></span></th>
            <th onclick="sortTbl('Gender')">Gender<span class="si"></span></th>
            <th onclick="sortTbl('Returns')">Returned<span class="si"></span></th>
            <th onclick="sortTbl('Churn')">Churn<span class="si"></span></th>
          </tr>
        </thead>
        <tbody id="tbl-body"></tbody>
      </table>
    </div>
    <div class="table-footer">
      <div class="table-info" id="tbl-info"></div>
      <div class="pagination" id="pagination"></div>
    </div>
  </div>

</main>

<script>
// ── EMBEDDED DATA ─────────────────────────────────────────────
const D = {
  total_records:250000,total_revenue:681342683,avg_order:2725.37,
  return_rate:40.12,churn_rate:19.93,unique_customers:10000,
  revenue_by_month:[
    {y:"2020",m:1,r:16019793},{y:"2020",m:2,r:14561178},{y:"2020",m:3,r:14960392},{y:"2020",m:4,r:14975268},{y:"2020",m:5,r:14783793},{y:"2020",m:6,r:15464951},{y:"2020",m:7,r:15498879},{y:"2020",m:8,r:15965832},{y:"2020",m:9,r:15463852},{y:"2020",m:10,r:15651700},{y:"2020",m:11,r:16267143},{y:"2020",m:12,r:15663393},
    {y:"2021",m:1,r:16044847},{y:"2021",m:2,r:14422742},{y:"2021",m:3,r:16044247},{y:"2021",m:4,r:15420558},{y:"2021",m:5,r:16053408},{y:"2021",m:6,r:15393267},{y:"2021",m:7,r:15660001},{y:"2021",m:8,r:15958820},{y:"2021",m:9,r:15545434},{y:"2021",m:10,r:15972267},{y:"2021",m:11,r:15963052},{y:"2021",m:12,r:16039614},
    {y:"2022",m:1,r:15770827},{y:"2022",m:2,r:14210416},{y:"2022",m:3,r:16010350},{y:"2022",m:4,r:15555754},{y:"2022",m:5,r:16148424},{y:"2022",m:6,r:15415501},{y:"2022",m:7,r:15849832},{y:"2022",m:8,r:15843003},{y:"2022",m:9,r:15540038},{y:"2022",m:10,r:15974026},{y:"2022",m:11,r:16025023},{y:"2022",m:12,r:16048082},
    {y:"2023",m:1,r:15918264},{y:"2023",m:2,r:14335434},{y:"2023",m:3,r:15971895},{y:"2023",m:4,r:15539826},{y:"2023",m:5,r:16099543},{y:"2023",m:6,r:15410499},{y:"2023",m:7,r:15848714},{y:"2023",m:8,r:15971082},{y:"2023",m:9,r:15618628},{y:"2023",m:10,r:16059688},{y:"2023",m:11,r:16132568},{y:"2023",m:12,r:16137083}
  ],
  category_data:[
    {cat:"Books",rev:204939601,orders:74912,returns:30229},
    {cat:"Clothing",rev:204532405,orders:75052,returns:30122},
    {cat:"Electronics",rev:136599467,orders:50185,returns:20271},
    {cat:"Home",rev:135271210,orders:49851,returns:20147}
  ],
  payment_data:[
    {pay:"Cash",rev:135705551,orders:49894},
    {pay:"Credit Card",rev:274152396,orders:100486},
    {pay:"Crypto",rev:67458123,orders:24783},
    {pay:"PayPal",rev:204026613,orders:74837}
  ],
  gender_data:[
    {gen:"Female",rev:342462421,orders:125560},
    {gen:"Male",rev:338880262,orders:124440}
  ],
  age_data:[
    {ag:"<25",rev:88089235,orders:33671},
    {ag:"25-34",rev:124770079,orders:47064},
    {ag:"35-44",rev:127355206,orders:47067},
    {ag:"45-54",rev:128737886,orders:46700},
    {ag:"55-64",rev:131922745,orders:47218},
    {ag:"65+",rev:80467532,orders:28280}
  ],
  quarterly:[
    {y:"2020",q:"Q1",r:45541363},{y:"2020",q:"Q2",r:45224012},{y:"2020",q:"Q3",r:46928563},{y:"2020",q:"Q4",r:47582236},
    {y:"2021",q:"Q1",r:46511836},{y:"2021",q:"Q2",r:46867233},{y:"2021",q:"Q3",r:47164255},{y:"2021",q:"Q4",r:47974933},
    {y:"2022",q:"Q1",r:45991593},{y:"2022",q:"Q2",r:47119679},{y:"2022",q:"Q3",r:47232873},{y:"2022",q:"Q4",r:48047131},
    {y:"2023",q:"Q1",r:46225593},{y:"2023",q:"Q2",r:47049868},{y:"2023",q:"Q3",r:47438424},{y:"2023",q:"Q4",r:48329339}
  ],
  churn_cat:[
    {cat:"Books",rate:19.924},{cat:"Clothing",rate:19.850},
    {cat:"Electronics",rate:19.884},{cat:"Home",rate:20.202}
  ],
  top_customers:[
    {id:33066,name:"Tyler Webb",spend:1047948,orders:388,churn:0},
    {id:25038,name:"Aaron Mclaughlin",spend:1035027,orders:382,churn:0},
    {id:31695,name:"Andrea Green",spend:1024768,orders:373,churn:0},
    {id:47484,name:"Holly Perez",spend:1018524,orders:375,churn:1},
    {id:40736,name:"Linda Pearson",spend:1014823,orders:374,churn:0},
    {id:13695,name:"Mary Black",spend:1009831,orders:370,churn:0},
    {id:18768,name:"Brandon Wise",spend:1009524,orders:372,churn:0},
    {id:41010,name:"Brian Reed",spend:1004834,orders:369,churn:1},
    {id:9261,name:"Amy Warner",spend:1003802,orders:371,churn:0},
    {id:10043,name:"Matthew Reynolds",spend:999804,orders:368,churn:0}
  ],
  rows:[
    {Customer_ID:21945,Customer_Name:"Zachary Smith",Purchase_Date:"2023-07-25",Product_Category:"Home",Product_Price:11,Quantity:4,Total_Purchase_Amount:5350,Payment_Method:"Credit Card",Customer_Age:70,Gender:"Female",Returns:1,Churn:0,Year:"2023"},
    {Customer_ID:21945,Customer_Name:"Zachary Smith",Purchase_Date:"2022-02-23",Product_Category:"Clothing",Product_Price:488,Quantity:5,Total_Purchase_Amount:5322,Payment_Method:"Cash",Customer_Age:70,Gender:"Female",Returns:1,Churn:0,Year:"2022"},
    {Customer_ID:3117,Customer_Name:"Dorothy Morgan",Purchase_Date:"2021-11-04",Product_Category:"Electronics",Product_Price:499,Quantity:5,Total_Purchase_Amount:5319,Payment_Method:"Credit Card",Customer_Age:47,Gender:"Female",Returns:0,Churn:0,Year:"2021"},
    {Customer_ID:27193,Customer_Name:"Rachel Cruz",Purchase_Date:"2023-05-02",Product_Category:"Books",Product_Price:488,Quantity:5,Total_Purchase_Amount:5315,Payment_Method:"PayPal",Customer_Age:23,Gender:"Male",Returns:0,Churn:0,Year:"2023"},
    {Customer_ID:48700,Customer_Name:"Bryan Wright",Purchase_Date:"2022-01-11",Product_Category:"Home",Product_Price:499,Quantity:5,Total_Purchase_Amount:5311,Payment_Method:"Credit Card",Customer_Age:27,Gender:"Female",Returns:1,Churn:0,Year:"2022"},
    {Customer_ID:35827,Customer_Name:"Michael Davis",Purchase_Date:"2021-10-18",Product_Category:"Books",Product_Price:11,Quantity:4,Total_Purchase_Amount:5307,Payment_Method:"PayPal",Customer_Age:47,Gender:"Male",Returns:0,Churn:1,Year:"2021"},
    {Customer_ID:32188,Customer_Name:"Alex Gonzalez",Purchase_Date:"2020-06-14",Product_Category:"Electronics",Product_Price:499,Quantity:5,Total_Purchase_Amount:5305,Payment_Method:"Cash",Customer_Age:34,Gender:"Female",Returns:0,Churn:0,Year:"2020"},
    {Customer_ID:18768,Customer_Name:"Brandon Wise",Purchase_Date:"2023-09-22",Product_Category:"Clothing",Product_Price:488,Quantity:5,Total_Purchase_Amount:5304,Payment_Method:"PayPal",Customer_Age:62,Gender:"Male",Returns:1,Churn:0,Year:"2023"},
    {Customer_ID:44820,Customer_Name:"Michelle Torres",Purchase_Date:"2022-08-30",Product_Category:"Books",Product_Price:11,Quantity:5,Total_Purchase_Amount:5298,Payment_Method:"Credit Card",Customer_Age:55,Gender:"Female",Returns:1,Churn:1,Year:"2022"},
    {Customer_ID:18768,Customer_Name:"Brandon Wise",Purchase_Date:"2022-10-15",Product_Category:"Home",Product_Price:499,Quantity:5,Total_Purchase_Amount:5296,Payment_Method:"PayPal",Customer_Age:62,Gender:"Male",Returns:0,Churn:0,Year:"2022"},
    {Customer_ID:48203,Customer_Name:"James Evans",Purchase_Date:"2020-03-09",Product_Category:"Clothing",Product_Price:488,Quantity:5,Total_Purchase_Amount:5290,Payment_Method:"PayPal",Customer_Age:57,Gender:"Male",Returns:1,Churn:0,Year:"2020"},
    {Customer_ID:7888,Customer_Name:"Robert Rodriguez",Purchase_Date:"2022-12-20",Product_Category:"Books",Product_Price:488,Quantity:5,Total_Purchase_Amount:5289,Payment_Method:"Credit Card",Customer_Age:68,Gender:"Male",Returns:0,Churn:1,Year:"2022"},
    {Customer_ID:8060,Customer_Name:"Ronald Allen",Purchase_Date:"2021-07-11",Product_Category:"Electronics",Product_Price:499,Quantity:5,Total_Purchase_Amount:5285,Payment_Method:"Cash",Customer_Age:57,Gender:"Male",Returns:0,Churn:0,Year:"2021"},
    {Customer_ID:48044,Customer_Name:"David Henderson",Purchase_Date:"2023-04-06",Product_Category:"Books",Product_Price:488,Quantity:5,Total_Purchase_Amount:5284,Payment_Method:"Crypto",Customer_Age:28,Gender:"Female",Returns:0,Churn:0,Year:"2023"},
    {Customer_ID:41010,Customer_Name:"Brian Reed",Purchase_Date:"2021-09-14",Product_Category:"Home",Product_Price:499,Quantity:5,Total_Purchase_Amount:5284,Payment_Method:"Cash",Customer_Age:48,Gender:"Male",Returns:0,Churn:1,Year:"2021"},
    {Customer_ID:40222,Customer_Name:"Cheryl Myers",Purchase_Date:"2022-09-13",Product_Category:"Home",Product_Price:499,Quantity:5,Total_Purchase_Amount:5284,Payment_Method:"Credit Card",Customer_Age:59,Gender:"Female",Returns:0,Churn:0,Year:"2022"},
    {Customer_ID:18768,Customer_Name:"Brandon Wise",Purchase_Date:"2021-03-28",Product_Category:"Books",Product_Price:488,Quantity:5,Total_Purchase_Amount:5281,Payment_Method:"Cash",Customer_Age:62,Gender:"Male",Returns:1,Churn:0,Year:"2021"},
    {Customer_ID:14963,Customer_Name:"Robert Williams",Purchase_Date:"2021-05-06",Product_Category:"Electronics",Product_Price:499,Quantity:5,Total_Purchase_Amount:5278,Payment_Method:"Credit Card",Customer_Age:50,Gender:"Male",Returns:0,Churn:0,Year:"2021"},
    {Customer_ID:12340,Customer_Name:"Jeffrey Harris",Purchase_Date:"2021-07-15",Product_Category:"Books",Product_Price:488,Quantity:5,Total_Purchase_Amount:5277,Payment_Method:"Credit Card",Customer_Age:34,Gender:"Female",Returns:1,Churn:1,Year:"2021"},
    {Customer_ID:25038,Customer_Name:"Aaron Mclaughlin",Purchase_Date:"2020-10-29",Product_Category:"Home",Product_Price:499,Quantity:5,Total_Purchase_Amount:5274,Payment_Method:"Credit Card",Customer_Age:69,Gender:"Female",Returns:1,Churn:0,Year:"2020"}
  ]
};

// ── HELPERS ──────────────────────────────────────────────────
const $ = id => document.getElementById(id);
const fmtM = v => v>=1e6?'$'+(v/1e6).toFixed(1)+'M':v>=1e3?'$'+(v/1e3).toFixed(1)+'K':'$'+v.toFixed(0);
const fmtN = v => v>=1e6?(v/1e6).toFixed(1)+'M':v>=1e3?Math.round(v/1e3)+'K':String(v);
const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const YRS = ["2020","2021","2022","2023"];
const COL = ['#4361ee','#7209b7','#f72585','#4cc9f0','#06d6a0','#ffd166','#ef233c','#fb8500'];
const GRD = '#252545';
Chart.defaults.color = '#7070a0';
Chart.defaults.font = {family:'Inter,sans-serif',size:11};

// ── STATE ────────────────────────────────────────────────────
let srt={col:null,dir:'asc'}, page=1;
const PS=20;
const CH={};

function gf() {
  return {
    yr:$('f-year').value, cat:$('f-cat').value, pay:$('f-pay').value,
    gen:$('f-gen').value, qtr:$('f-qtr').value, ret:$('f-ret').value, churn:$('f-churn').value
  };
}
function resetFilters() {
  ['f-year','f-cat','f-pay','f-gen','f-qtr','f-ret','f-churn'].forEach(id=>$(id).value='All');
  $('tbl-search').value='';
  page=1; updateAll();
}

// ── FILTER HELPERS ───────────────────────────────────────────
const qMonths={Q1:[1,2,3],Q2:[4,5,6],Q3:[7,8,9],Q4:[10,11,12]};
const qStrs={Q1:['01','02','03'],Q2:['04','05','06'],Q3:['07','08','09'],Q4:['10','11','12']};

function revMonths(f, overrideYr) {
  let d = D.revenue_by_month;
  const yr = overrideYr || f.yr;
  if (yr !== 'All') d = d.filter(r=>r.y===yr);
  if (f.qtr !== 'All') d = d.filter(r=>qMonths[f.qtr].includes(r.m));
  return d;
}
function revTotal(f) { return revMonths(f).reduce((s,r)=>s+r.r,0); }

function filteredRows(f) {
  let d = D.rows;
  if (f.yr!=='All') d=d.filter(r=>r.Year===f.yr);
  if (f.cat!=='All') d=d.filter(r=>r.Product_Category===f.cat);
  if (f.pay!=='All') d=d.filter(r=>r.Payment_Method===f.pay);
  if (f.gen!=='All') d=d.filter(r=>r.Gender===f.gen);
  if (f.ret!=='All') d=d.filter(r=>f.ret==='1'?r.Returns===1:r.Returns===0);
  if (f.churn!=='All') d=d.filter(r=>f.churn==='1'?r.Churn===1:r.Churn===0);
  if (f.qtr!=='All') d=d.filter(r=>{const m=r.Purchase_Date.slice(5,7);return qStrs[f.qtr].includes(m);});
  const q=($('tbl-search').value||'').toLowerCase();
  if(q) d=d.filter(r=>(r.Customer_Name||'').toLowerCase().includes(q)||(r.Product_Category||'').toLowerCase().includes(q)||(r.Payment_Method||'').toLowerCase().includes(q)||String(r.Customer_ID).includes(q));
  return d;
}

// ── KPIs ─────────────────────────────────────────────────────
function updateKPIs(f) {
  const totalRev = revTotal(f);
  const fr = filteredRows(f);
  const scale = D.total_records / D.rows.length;
  const orders = Math.round(fr.length * scale);
  const aov = fr.length>0 ? fr.reduce((s,r)=>s+r.Total_Purchase_Amount,0)/fr.length : D.avg_order;
  const retRate = fr.length>0 ? fr.filter(r=>r.Returns===1).length/fr.length*100 : D.return_rate;
  const churnRate = fr.length>0 ? fr.filter(r=>r.Churn===1).length/fr.length*100 : D.churn_rate;
  const isAll = Object.values(f).every(v=>v==='All');
  const uniqueC = isAll ? D.unique_customers : Math.max(1, new Set(fr.map(r=>r.Customer_ID)).size * Math.round(scale/5));

  $('kv-rev').textContent = fmtM(totalRev);
  $('kv-ord').textContent = fmtN(orders);
  $('kv-cust').textContent = fmtN(uniqueC);
  $('kv-aov').textContent = '$'+Math.round(aov).toLocaleString();
  $('kv-ret').textContent = retRate.toFixed(1)+'%';
  $('kv-churn').textContent = churnRate.toFixed(1)+'%';
  $('hdr-rev').textContent = fmtM(totalRev);
  $('hdr-cust').textContent = fmtN(uniqueC);
}

// ── DESTROY/REBUILD CHARTS ───────────────────────────────────
function dc(id){if(CH[id]){CH[id].destroy();delete CH[id];}}

function buildRevChart(f) {
  dc('rev');
  const ctx=$('c-rev').getContext('2d');
  const yrs = f.yr==='All' ? YRS : [f.yr];
  const datasets = yrs.map((yr,i)=>{
    const md=Array(12).fill(0);
    revMonths(f, yr).forEach(r=>{md[r.m-1]=r.r/1e6;});
    return {
      label:yr, data:md,
      borderColor:COL[i], backgroundColor:COL[i]+'15',
      borderWidth:2, pointRadius:3, pointHoverRadius:6,
      tension:0.4, fill:yrs.length===1
    };
  });
  $('rev-badge').textContent = f.yr==='All'?'All Years':f.yr;
  CH.rev = new Chart(ctx,{
    type:'line', data:{labels:MON,datasets},
    options:{
      responsive:true, maintainAspectRatio:false,
      plugins:{legend:{display:yrs.length>1,labels:{boxWidth:10,padding:8,font:{size:10}}},tooltip:{callbacks:{label:c=>' $'+c.raw.toFixed(1)+'M'}}},
      scales:{x:{grid:{color:GRD},ticks:{font:{size:10}}},y:{grid:{color:GRD},ticks:{font:{size:10},callback:v=>'$'+v.toFixed(0)+'M'}}},
      animation:{duration:600}
    }
  });
}

function buildCatChart(f) {
  dc('cat');
  const ctx=$('c-cat').getContext('2d');
  let d=D.category_data;
  if(f.cat!=='All') d=d.filter(r=>r.cat===f.cat);
  CH.cat = new Chart(ctx,{
    type:'doughnut',
    data:{labels:d.map(r=>r.cat),datasets:[{data:d.map(r=>r.rev/1e6),backgroundColor:COL,borderColor:'#0f0f1e',borderWidth:3,hoverOffset:8}]},
    options:{
      responsive:true, maintainAspectRatio:false,
      plugins:{legend:{position:'bottom',labels:{boxWidth:10,padding:8,font:{size:10}}},tooltip:{callbacks:{label:c=>' '+c.label+': $'+c.raw.toFixed(1)+'M'}}},
      animation:{duration:600}
    }
  });
}

function buildQtrChart(f) {
  dc('qtr');
  const ctx=$('c-qtr').getContext('2d');
  let d=D.quarterly;
  if(f.yr!=='All') d=d.filter(r=>r.y===f.yr);
  if(f.qtr!=='All') d=d.filter(r=>r.q===f.qtr);
  const yrs=[...new Set(d.map(r=>r.y))];
  const qs=['Q1','Q2','Q3','Q4'];
  const datasets=yrs.map((yr,i)=>({
    label:yr,
    data:qs.map(q=>{const found=d.find(r=>r.y===yr&&r.q===q);return found?found.r/1e6:0;}),
    backgroundColor:COL[i]+'cc', borderRadius:4, borderSkipped:false
  }));
  CH.qtr = new Chart(ctx,{
    type:'bar', data:{labels:qs,datasets},
    options:{
      responsive:true, maintainAspectRatio:false,
      plugins:{legend:{display:yrs.length>1,labels:{boxWidth:10,padding:8,font:{size:10}}},tooltip:{callbacks:{label:c=>' '+c.dataset.label+': $'+c.raw.toFixed(1)+'M'}}},
      scales:{x:{grid:{color:GRD},ticks:{font:{size:10}}},y:{grid:{color:GRD},ticks:{font:{size:10},callback:v=>'$'+v.toFixed(0)+'M'}}},
      animation:{duration:600}
    }
  });
}

function buildPayChart(f) {
  dc('pay');
  const ctx=$('c-pay').getContext('2d');
  let d=D.payment_data;
  if(f.pay!=='All') d=d.filter(r=>r.pay===f.pay);
  CH.pay = new Chart(ctx,{
    type:'bar',
    data:{labels:d.map(r=>r.pay),datasets:[{label:'Revenue',data:d.map(r=>r.rev/1e6),backgroundColor:[COL[4],COL[0],COL[2],COL[3]],borderRadius:6,borderSkipped:false}]},
    options:{
      responsive:true, maintainAspectRatio:false, indexAxis:'y',
      plugins:{legend:{display:false},tooltip:{callbacks:{label:c=>' $'+c.raw.toFixed(1)+'M'}}},
      scales:{x:{grid:{color:GRD},ticks:{font:{size:10},callback:v=>'$'+v+'M'}},y:{grid:{color:GRD},ticks:{font:{size:10}}}},
      animation:{duration:600}
    }
  });
}

function buildAgeChart(f) {
  dc('age');
  const ctx=$('c-age').getContext('2d');
  const d=D.age_data;
  CH.age = new Chart(ctx,{
    type:'bar',
    data:{labels:d.map(r=>r.ag),datasets:[
      {label:'Revenue ($M)',data:d.map(r=>r.rev/1e6),backgroundColor:COL[0]+'cc',borderRadius:4,yAxisID:'y'},
      {label:'Orders (K)',data:d.map(r=>r.orders/1e3),backgroundColor:COL[2]+'cc',borderRadius:4,yAxisID:'y2'}
    ]},
    options:{
      responsive:true, maintainAspectRatio:false,
      plugins:{legend:{labels:{boxWidth:10,padding:8,font:{size:10}}},tooltip:{callbacks:{label:c=>c.datasetIndex===0?' $'+c.raw.toFixed(1)+'M':' '+c.raw.toFixed(1)+'K'}}},
      scales:{
        x:{grid:{color:GRD},ticks:{font:{size:10}}},
        y:{grid:{color:GRD},ticks:{font:{size:10},callback:v=>'$'+v+'M'},position:'left'},
        y2:{grid:{display:false},ticks:{font:{size:10},callback:v=>v+'K'},position:'right'}
      },
      animation:{duration:600}
    }
  });
}

function buildGenChart(f) {
  dc('gen');
  const ctx=$('c-gen').getContext('2d');
  let d=D.gender_data;
  if(f.gen!=='All') d=d.filter(r=>r.gen===f.gen);
  CH.gen = new Chart(ctx,{
    type:'polarArea',
    data:{
      labels:d.map(r=>r.gen+' \u2013 $'+(r.rev/1e6).toFixed(0)+'M'),
      datasets:[{data:d.map(r=>r.rev/1e6),backgroundColor:['rgba(247,37,133,0.6)','rgba(67,97,238,0.6)'],borderColor:['#f72585','#4361ee'],borderWidth:2}]
    },
    options:{
      responsive:true, maintainAspectRatio:false,
      plugins:{legend:{position:'bottom',labels:{boxWidth:10,padding:8,font:{size:10}}},tooltip:{callbacks:{label:c=>' $'+c.raw.toFixed(1)+'M'}}},
      scales:{r:{grid:{color:GRD},ticks:{font:{size:9},callback:v=>'$'+v+'M'}}},
      animation:{duration:600}
    }
  });
}

// ── CHURN BARS ───────────────────────────────────────────────
const catColors={Books:'#4cc9f0',Clothing:'#f72585',Electronics:'#4361ee',Home:'#ffd166'};
function buildChurnBars(f) {
  let d=D.churn_cat;
  if(f.cat!=='All') d=d.filter(r=>r.cat===f.cat);
  const maxR=Math.max(...d.map(r=>r.rate));
  $('churn-bars').innerHTML=d.map(r=>`
    <div>
      <div class="progress-label"><span class="progress-name">${r.cat}</span><span class="progress-val">${r.rate.toFixed(1)}%</span></div>
      <div class="progress-bar"><div class="progress-fill" style="width:${(r.rate/maxR*100).toFixed(1)}%;background:${catColors[r.cat]||'#4361ee'}"></div></div>
    </div>
  `).join('');
}

// ── TOP CUSTOMERS ────────────────────────────────────────────
function buildTopCust(f) {
  let d=D.top_customers.slice(0,10);
  if(f.churn!=='All') d=d.filter(r=>f.churn==='1'?r.churn===1:r.churn===0);
  $('top-cust-body').innerHTML=d.map((r,i)=>{
    const rc=i===0?'r1':i===1?'r2':i===2?'r3':'rn';
    return `<tr>
      <td><span class="rank ${rc}">${i+1}</span></td>
      <td style="color:var(--text)">${r.name}</td>
      <td style="color:var(--green);font-weight:700">${fmtM(r.spend)}</td>
      <td style="color:var(--muted)">${r.orders}</td>
      <td><span class="badge ${r.churn?'byes':'bno'}">${r.churn?'Churned':'Active'}</span></td>
    </tr>`;
  }).join('');
}

// ── SORT ─────────────────────────────────────────────────────
function sortTbl(col) {
  document.querySelectorAll('#main-tbl th').forEach(th=>th.classList.remove('sa','sd'));
  if(srt.col===col) srt.dir=srt.dir==='asc'?'desc':'asc';
  else {srt.col=col;srt.dir='asc';}
  const th=Array.from(document.querySelectorAll('#main-tbl th')).find(t=>t.getAttribute('onclick')&&t.getAttribute('onclick').includes("'"+col+"'"));
  if(th) th.classList.add(srt.dir==='asc'?'sa':'sd');
  page=1; renderTable();
}

// ── TABLE ────────────────────────────────────────────────────
function renderTable() {
  const f=gf();
  let d=filteredRows(f);
  if(srt.col) d=[...d].sort((a,b)=>{
    let va=a[srt.col],vb=b[srt.col];
    if(typeof va==='number') return srt.dir==='asc'?va-vb:vb-va;
    return srt.dir==='asc'?String(va).localeCompare(String(vb)):String(vb).localeCompare(String(va));
  });
  const total=d.length;
  const start=(page-1)*PS;
  const pg=d.slice(start,start+PS);
  const catBadge={Electronics:'be',Clothing:'bc',Home:'bh',Books:'bb'};
  const payBadge={'Credit Card':'bcc',PayPal:'bpp',Cash:'bca',Crypto:'bcr'};
  $('tbl-body').innerHTML=pg.map(r=>`
    <tr>
      <td style="color:var(--muted)">#${r.Customer_ID}</td>
      <td style="font-weight:500">${r.Customer_Name}</td>
      <td style="color:var(--muted)">${r.Purchase_Date}</td>
      <td><span class="badge ${catBadge[r.Product_Category]||''}">${r.Product_Category}</span></td>
      <td style="color:var(--yellow);font-weight:700">$${r.Total_Purchase_Amount.toLocaleString()}</td>
      <td>${r.Quantity}</td>
      <td><span class="badge ${payBadge[r.Payment_Method]||''}">${r.Payment_Method}</span></td>
      <td style="color:var(--muted)">${r.Customer_Age}</td>
      <td style="color:var(--muted)">${r.Gender}</td>
      <td><span class="badge ${r.Returns===1?'byes':'bno'}">${r.Returns===1?'Yes':'No'}</span></td>
      <td><span class="badge ${r.Churn===1?'byes':'bno'}">${r.Churn===1?'Churned':'Active'}</span></td>
    </tr>
  `).join('');
  $('tbl-info').textContent=total===0?'No records match filters':`Showing ${start+1}\u2013${Math.min(start+PS,total)} of ${total} records (top-500 sample)`;
  $('fc').textContent=fmtN(total);
  buildPagination(total);
}

function buildPagination(total) {
  const pages=Math.ceil(total/PS);
  let html='';
  const btn=(lbl,p,active=false,disabled=false)=>`<button class="page-btn${active?' active':''}" ${disabled?'disabled':''} onclick="goPage(${p})">${lbl}</button>`;
  html+=btn('&#8249;',page-1,false,page<=1);
  const s=Math.max(1,page-2), e=Math.min(pages,page+2);
  for(let i=s;i<=e;i++) html+=btn(i,i,i===page);
  html+=btn('&#8250;',page+1,false,page>=pages);
  $('pagination').innerHTML=html;
}

function goPage(p){page=p;renderTable();}

// ── UPDATE ALL ───────────────────────────────────────────────
function updateAll() {
  const f=gf();
  updateKPIs(f);
  buildRevChart(f);
  buildCatChart(f);
  buildQtrChart(f);
  buildPayChart(f);
  buildAgeChart(f);
  buildGenChart(f);
  buildChurnBars(f);
  buildTopCust(f);
  page=1;
  renderTable();
}

// ── EVENT LISTENERS ──────────────────────────────────────────
['f-year','f-cat','f-pay','f-gen','f-qtr','f-ret','f-churn'].forEach(id=>{
  $(id).addEventListener('change',()=>{page=1;updateAll();});
});

// ── INIT ─────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded',()=>{
  $('ft').textContent=D.total_records.toLocaleString();
  updateAll();
});
</script>
</body>
</html>'''

with open(r'c:\Users\rajjj\Desktop\Internship\customer\live_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Dashboard written successfully!")
print(f"File size: {len(html):,} bytes")
