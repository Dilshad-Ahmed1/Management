# Dashboard Configuration File
# Customize your dashboard settings here

# KPI Thresholds
REORDER_POINT = 20  # Items below this trigger warning
CRITICAL_ITEMS_THRESHOLD = 3  # Number that triggers pulsing animation
HEALTHY_STOCK_MIN = 25  # Green status
LOW_STOCK_MIN = 15  # Yellow status
# Below LOW_STOCK_MIN = Red/Critical status

# Forecast Settings
FORECAST_ACCURACY_EXCELLENT = 90  # Green indicator
FORECAST_ACCURACY_GOOD = 80  # Yellow indicator
# Below FORECAST_ACCURACY_GOOD = Red indicator

# Price Settings
AVERAGE_PRICE_PER_UNIT = 50  # Used for stock value calculation

# Activity Feed
MAX_RFID_EVENTS = 10  # Number of recent RFID scans to show

# Chart Settings
DEFAULT_COLOR_SCHEME = 'YlOrRd'  # For heatmap
CHART_HEIGHT = 400  # Default chart height in pixels

# Animation Settings
ANIMATION_SPEED_MS = 30  # Default animation speed

# Color Schemes (CSS Gradients)
KPI_COLORS = {
    'blue': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    'red': 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
    'green': 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    'orange': 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)'
}

# Status Colors for Treemap
STATUS_COLORS = {
    'Healthy': '#28a745',  # Green
    'Low': '#ffc107',      # Yellow
    'Critical': '#dc3545'  # Red
}

# Theme Settings
DEFAULT_THEME = 'light'  # 'light' or 'dark'

# Data Refresh
CACHE_TTL = 300  # Cache time-to-live in seconds (5 minutes)
