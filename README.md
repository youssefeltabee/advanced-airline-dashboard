# Airline Performance Dashboard

Interactive dashboard analyzing US airline performance metrics including flight delays, cancellations, carrier comparisons, and geographic distribution.

## Features

- **Performance Metrics Dashboard**
  - Total flights count
  - Average departure/arrival delays
  - Unique carriers tracked

- **Interactive Charts**
  - Carrier performance pie charts with multi-select filtering
  - Delay analysis bar charts (Departure vs Arrival)
  - Flight distribution histogram by distance
  - Top 10 routes visualization
  - Monthly flight trends line chart
  - State-wise flight distribution choropleth map
  - Delay distribution violin plots

- **Real-time Filtering**
  - Filter by carrier(s)
  - Interactive hover tooltips
  - Zoom and pan capabilities

## Tech Stack

- Python 3.x
- Pandas - Data processing
- Plotly - Interactive visualizations
- Dash - Web dashboard framework
- Dash Bootstrap Components - Responsive UI

## Installation

```bash
pip install pandas plotly dash dash-bootstrap-components
```

## Usage

```bash
python advanced_airline_dashboard.py
```

Opens at `http://127.0.0.1:8050`

## Data Source

Uses IBM-hosted airline dataset with 2000 sampled flights including:
- Flight details (dates, times, distances)
- Delay information (departure/arrival)
- Carrier information
- Origin/destination cities and states
- Cancellation codes and reasons

## Project Structure

```
.
├── advanced_airline_dashboard.py   # Main dashboard application
├── README.md
├── requirements.txt
└── .gitignore
```

## Key Insights Demonstrated

- Comparative analysis across multiple carriers
- Delay pattern identification
- Geographic distribution analysis
- Cancellation reason breakdown
- Seasonal flight patterns

## License

MIT License
