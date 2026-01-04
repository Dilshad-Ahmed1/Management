# 📊 Dashboard Visual Components Overview

## 🎨 Design System

### Color Palette

#### KPI Card Gradients:
1. **Blue Gradient** (Total Stock Value)
   - Start: `#667eea` (Cornflower Blue)
   - End: `#764ba2` (Purple)
   - Usage: Financial metrics, totals

2. **Red Gradient** (Critical Alerts)
   - Start: `#f093fb` (Light Pink)
   - End: `#f5576c` (Red)
   - Usage: Warnings, items below reorder point
   - Special: Pulsing animation when >3 items

3. **Green Gradient** (Success/Health)
   - Start: `#4facfe` (Sky Blue)
   - End: `#00f2fe` (Cyan)
   - Usage: Positive metrics, forecast accuracy

4. **Orange Gradient** (Activity)
   - Start: `#fa709a` (Pink)
   - End: `#fee140` (Yellow)
   - Usage: Activity metrics, scans

### Stock Status Colors:
- 🟢 **Healthy**: `#28a745` (≥25 units)
- 🟡 **Low**: `#ffc107` (15-24 units)
- 🔴 **Critical**: `#dc3545` (<15 units)

## 📊 KPI Dashboard Layout

```
┌─────────────────────────────────────────────────────────┐
│                    📊 KPI Dashboard                      │
│            Real-time Inventory Performance Metrics       │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐   │
│  │  BLUE   │  │   RED   │  │  GREEN  │  │ ORANGE  │   │
│  │ Stock   │  │ Below   │  │Forecast │  │  RFID   │   │
│  │ Value   │  │Reorder  │  │Accuracy │  │ Scans   │   │
│  │ $X,XXX  │  │   XX    │  │  XX.X%  │  │   XX    │   │
│  │  ↑ $XX  │  │ ⚠️ Pulse│  │ 🟢/🟡/🔴 │  │  ↑ +X   │   │
│  └─────────┘  └─────────┘  └─────────┘  └─────────┘   │
│                                                           │
├─────────────────────────────────┬─────────────────────┤
│                                 │                       │
│    🎯 Inventory Health Score    │  🔔 Recent Activity  │
│    ┌─────────────────────┐      │  ┌───────────────┐  │
│    │      Gauge Chart     │      │  │ 🕐 12:30 PM   │  │
│    │      0 ──┬── 100     │      │  │ Engine oil    │  │
│    │          │           │      │  │ Qty: 50       │  │
│    │      ◄───┼───►       │      │  ├───────────────┤  │
│    │       XX%            │      │  │ 🕐 12:25 PM   │  │
│    │   Red│Yel│Green      │      │  │ Polish        │  │
│    └─────────────────────┘      │  │ Qty: 30       │  │
│                                 │  └───────────────┘  │
│                                 │  (scrollable list)  │
├─────────────────────────────────┴─────────────────────┤
│                                                           │
│         📦 Current Inventory Breakdown                   │
│                                                           │
│  ┌──────────────────┐       ┌──────────────────┐        │
│  │   Bar Chart      │       │    Pie Chart     │        │
│  │   Stock Levels   │       │   Distribution   │        │
│  └──────────────────┘       └──────────────────┘        │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

## 📈 Analytics Hub Layout

```
┌─────────────────────────────────────────────────────────┐
│  ┌───────┐          📈 Analytics Hub                     │
│  │ 🧭 Nav│      Advanced Data Visualizations             │
│  │ Menu  │                                               │
│  │       │  ┌─────────────────────────────────────────┐ │
│  │ 🔥Heat│  │    🔥 DEMAND HEATMAP                     │ │
│  │ 🔗Corr│  │                                          │ │
│  │ 📊Time│  │         Hour of Day (0-23)               │ │
│  │ 🌳Tree│  │    Mon │████████░░░░░░░░░░░░░│           │ │
│  │       │  │    Tue │███████████░░░░░░░░░│   Warm    │ │
│  │ ⚙️    │  │    Wed │████████████░░░░░░░│   Colors   │ │
│  │Settings│  │    Thu │██████████░░░░░░░░│   Yellow   │ │
│  │       │  │    Fri │█████████░░░░░░░░░│   to Red   │ │
│  │ Color │  │    Sat │████░░░░░░░░░░░░░│             │ │
│  │Scheme │  │    Sun │███░░░░░░░░░░░░░░│             │ │
│  └───────┘  └─────────────────────────────────────────┘ │
│                                                           │
│  ┌────────────────────────────────────────────────────┐  │
│  │    🔗 PRODUCT CORRELATION MATRIX                   │  │
│  │                                                     │  │
│  │              Product Names (X-axis)                │  │
│  │    Prod A │ 1.0│0.8│0.6│0.3│...                   │  │
│  │    Prod B │0.8│1.0│0.5│0.4│... RdBu Colors        │  │
│  │    Prod C │0.6│0.5│1.0│0.7│... (Red=+, Blue=-)    │  │
│  │    Prod D │0.3│0.4│0.7│1.0│...                    │  │
│  └────────────────────────────────────────────────────┘  │
│                                                           │
│  ┌────────────────────────────────────────────────────┐  │
│  │    📊 ANIMATED TIME SERIES              ⏯️ Controls│  │
│  │                                                     │  │
│  │    Demand                                          │  │
│  │    200├─────────────────────────────────────       │  │
│  │       │   ╱╲   Actual ─────                        │  │
│  │    150├──╱──╲─╱────╲   Predicted -----            │  │
│  │       │ ╱    ╳      ╲╱╲                            │  │
│  │    100├╱─────────────────╲─                        │  │
│  │       │    Confidence Interval (shaded)            │  │
│  │     50└────────────────────────────────            │  │
│  │        Jan  Feb  Mar  Apr  May  Jun                │  │
│  │                                                     │  │
│  │    MAE: 5.2   RMSE: 6.8   Accuracy: 92.3%         │  │
│  └────────────────────────────────────────────────────┘  │
│                                                           │
│  ┌────────────────────────────────────────────────────┐  │
│  │    🌳 INVENTORY TREEMAP (Click to Zoom)            │  │
│  │                                                     │  │
│  │  ┌──── Inventory ────────────────────────────────┐ │  │
│  │  │  ┌─ Engine ─┐  ┌──── Fluids ────┐            │ │  │
│  │  │  │ Oil  │Air│  │ Brake  │ Engine│            │ │  │
│  │  │  │ 🟢25 │🔴│  │ 🟡12   │ 🟢25  │   Colors:  │ │  │
│  │  │  └──────┴───┘  └────────┴───────┘   🟢 >25   │ │  │
│  │  │  ┌── Brakes ─┐ ┌── Electrical ──┐   🟡 15-24 │ │  │
│  │  │  │ Pads  │   │ │ Bulbs │Battery│   🔴 <15   │ │  │
│  │  │  │ 🔴15  │   │ │ 🔴10  │ 🟢25  │            │ │  │
│  │  │  └───────┴───┘ └───────┴───────┘            │ │  │
│  │  └───────────────────────────────────────────────┘ │  │
│  └────────────────────────────────────────────────────┘  │
│                                                           │
│  ┌────────────────────────────────────────────────────┐  │
│  │              💡 KEY INSIGHTS                        │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐          │  │
│  │  │ Peak     │  │ Product  │  │ Stock    │          │  │
│  │  │ Demand   │  │ Bundling │  │ Alerts   │          │  │
│  │  │ Times    │  │ Opps     │  │          │          │  │
│  │  └──────────┘  └──────────┘  └──────────┘          │  │
│  └────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

## ✨ Animation Effects

### 1. **Pulsing Alert** (Critical Items)
```css
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}
Duration: 2s infinite
```

### 2. **Hover Lift** (All Cards)
```css
transform: translateY(-5px);
box-shadow: 0 8px 15px rgba(0,0,0,0.2);
transition: 0.3s ease
```

### 3. **Page Fade In**
```css
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
Duration: 0.5s
```

### 4. **Activity Item Slide** (Feed Items)
```css
transform: translateX(5px);
transition: 0.2s ease
```

## 📐 Spacing & Typography

### Card Padding: `20px`
### Border Radius: `10-15px`
### Font Sizes:
- KPI Value: `2.5em` (bold)
- KPI Label: `1.1em` (uppercase, letter-spacing: 1px)
- Section Headers: `1.3em` (bold)
- Activity Time: `0.8em`
- Activity Product: Normal (bold)

## 🎯 Interactive Elements

### Clickable:
- ✅ Treemap boxes (zoom in/out)
- ✅ Correlation matrix cells
- ✅ Theme toggle button
- ✅ Animation controls
- ✅ Filter dropdowns

### Hoverable:
- ✅ All KPI cards (lift effect)
- ✅ Activity feed items (slide effect)
- ✅ Chart elements (tooltips)
- ✅ Navigation items (scale effect)

### Tooltips Show:
- Exact values in heatmap
- Correlation coefficients
- Product details in treemap
- Time series data points
- RFID scan details

## 📊 Chart Specifications

### Heatmap:
- **Type**: Plotly Heatmap
- **Color Scale**: YlOrRd (Yellow → Orange → Red)
- **X-Axis**: 24 hours (0-23)
- **Y-Axis**: 7 days (Mon-Sun)
- **Hover**: Day, Hour, Demand quantity

### Correlation Matrix:
- **Type**: Plotly Heatmap
- **Color Scale**: RdBu (Red ↔ Blue)
- **Range**: -1 to +1
- **Display**: Values shown in cells

### Time Series:
- **Type**: Plotly Line
- **Lines**: Actual (solid), Predicted (dashed)
- **Area**: Confidence interval (shaded)
- **Colors**: Blue (#2E86AB), Purple (#A23B72)

### Treemap:
- **Type**: Plotly Treemap
- **Hierarchy**: Inventory → Category → Product
- **Size**: By quantity
- **Color**: By status (green/yellow/red)

### Gauge:
- **Type**: Plotly Indicator
- **Range**: 0-100
- **Zones**: Red (0-50), Yellow (50-75), Green (75-100)
- **Needle**: Dynamic value display

## 🎨 Sidebar Elements

### Dashboard Sidebar:
- Theme toggle button
- Dashboard info card
- Last updated timestamp
- Total products count
- Total inventory
- Average stock

### Analytics Hub Sidebar:
- Navigation menu (radio buttons)
- Color scheme selector
- Settings panel
- Tips/info box

---

**This visual reference helps understand the complete design system** 🎨
