from flask import Flask, render_template, jsonify, request
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# Try to import your PocketOption API module. Update this import to match your repo's package name.
try:
    # from pocketoption_api import PocketOptionClient
    PocketOptionClient = None
except Exception:
    PocketOptionClient = None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/history')
def history():
    """Return OHLC candles in a simple JSON format.
    Query params: symbol (optional), from (unix), to (unix), interval (e.g., 1,5,15,60 in minutes)
    """
    symbol = request.args.get('symbol', 'BTCUSDT')
    try:
        _from = int(request.args.get('from', "0"))
        _to = int(request.args.get('to', str(int(datetime.utcnow().timestamp()))))
    except ValueError:
        return jsonify({'error': 'invalid from/to'}), 400
    interval = int(request.args.get('interval', '60'))

    # If you have a PocketOption client in your repo, call it here to fetch real data.
    # Example (pseudo):
    # if PocketOptionClient:
    #     client = PocketOptionClient()
    #     candles = client.get_candles(symbol, interval, _from, _to)
    #     return jsonify(candles)

    # Fallback: generate sample data (OHLC)
    if _from == 0:
        to_dt = datetime.utcfromtimestamp(_to)
        from_dt = to_dt - timedelta(hours=24)
        _from = int(from_dt.timestamp())

    # Generate synthetic candles from _from to _to with step=interval
    candles = []
    t = datetime.utcfromtimestamp(_from)
    end = datetime.utcfromtimestamp(_to)
    last_close = 30000.0  # starting price (sample)
    while t <= end:
        open_p = last_close
        high = open_p + random.uniform(0, 200)
        low = open_p - random.uniform(0, 200)
        close = random.uniform(low, high)
        volume = random.uniform(1, 100)
        candles.append({
            'time': int(t.timestamp()),
            'open': round(open_p, 6),
            'high': round(high, 6),
            'low': round(low, 6),
            'close': round(close, 6),
            'volume': round(volume, 6),
        })
        last_close = close
        t += timedelta(minutes=interval)

    return jsonify({
        'symbol': symbol,
        'interval': interval,
        'candles': candles,
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
