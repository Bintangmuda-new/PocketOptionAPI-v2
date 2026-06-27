```markdown name=README.md
# Web UI (TradingView) - Branch: web-ui-tradingview

This branch adds a minimal Flask web UI that embeds a TradingView chart widget and provides a stub endpoint to return OHLC history data.

Files added:
- `app.py` - simple Flask server that serves the UI and `/api/history` stub
- `templates/index.html` - main page with TradingView embed and simple controls
- `static/css/style.css` - small stylesheet
- `requirements.txt` - Python dependencies

How to run locally:

1. Create a Python virtual environment and install dependencies:

   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

2. Run the server:

   python app.py

3. Open http://localhost:8080 in your browser.

Integration notes:
- The current implementation uses TradingView's public embeddable widget (`https://s3.tradingview.com/tv.js`).
- To feed pocketoption data into TradingView you have two paths:
  1. Use TradingView Charting Library (self-hosted, commercial license) and implement the UDF datafeed that calls `/api/history`.
  2. Continue using the public widget and let users change symbols to providers supported by TradingView.

Next steps I can implement for you (choose one):
- Implement a UDF-compatible datafeed and integrate your PocketOption API as the backend source.
- Add real-time streaming (WebSocket) from PocketOption to the chart (requires Charting Library).
- Wire the `/api/history` endpoint to the actual PocketOptionAPI functions in this repo (tell me the module/class to import).

