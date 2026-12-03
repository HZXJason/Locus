#!/usr/bin/env python3
"""
Locus Localhost Bridge Starter Kit (Zero External Dependencies)
===============================================================
Drop-in Python 3 bridge server implementing:
  - GET /health
  - GET /symbols?q=...
  - GET /bars?symbol=...&timeframe=...&limit=...
  - GET /studies?symbol=...&timeframe=...   <-- Custom Python overlays & Buy/Sell markers!

Run:
    python3 docs/examples/locus_bridge_example.py

Then inside Locus -> Data Sources -> add http://127.0.0.1:8787 for Crypto / US / CN.

Tip: Swap `generate_demo_bars()` with `akshare`, `yfinance`, `ccxt`, `tushare`,
or your local Parquet / DuckDB factor database to project Python strategies straight
onto Locus's 120fps chart without learning Pine Script!
"""

from __future__ import annotations

import json
import math
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8787

TIMEFRAME_MS = {
    "1m": 60_000,
    "5m": 300_000,
    "15m": 900_000,
    "30m": 1_800_000,
    "1h": 3_600_000,
    "4h": 14_400_000,
    "1D": 86_400_000,
    "1W": 604_800_000,
}


def generate_demo_bars(symbol: str, timeframe: str, limit: int = 300) -> list[dict]:
    """Deterministic OHLCV series (replace with akshare / yfinance / local DB)."""
    step = TIMEFRAME_MS.get(timeframe, 3_600_000)
    now_aligned = (int(time.time() * 1000) // step) * step
    start = now_aligned - (limit - 1) * step
    seed = sum(ord(ch) for ch in symbol)
    price = 100.0 + (seed % 50) * 2.5
    bars: list[dict] = []
    for i in range(limit):
        t = start + i * step
        wave = math.sin(i * 0.12 + seed * 0.01) * 1.4 + math.cos(i * 0.045) * 0.8
        drift = 0.05 * math.sin(i * 0.02)
        o = price
        c = max(1.0, o + wave * 0.45 + drift)
        spread = abs(math.sin(i * 0.37 + seed)) * 0.9 + 0.25
        h = max(o, c) + spread
        l = max(0.5, min(o, c) - spread * 0.85)
        vol = round(1000.0 + abs(math.cos(i * 0.23)) * 4500.0, 2)
        bars.append(
            {
                "time": t,
                "open": round(o, 4),
                "high": round(h, 4),
                "low": round(l, 4),
                "close": round(c, 4),
                "volume": vol,
            }
        )
        price = c
    return bars


def ema(values: list[float], period: int) -> list[float]:
    alpha = 2.0 / (period + 1.0)
    out: list[float] = []
    cur = None
    for v in values:
        cur = v if cur is None else cur * (1.0 - alpha) + v * alpha
        out.append(cur)
    return out


def build_python_studies(symbol: str, timeframe: str) -> dict:
    """Example custom Python study: EMA(9)/EMA(21) cross overlay + Z-Score sub-pane + signal markers."""
    bars = generate_demo_bars(symbol, timeframe, limit=300)
    closes = [b["close"] for b in bars]
    times = [b["time"] for b in bars]
    fast = ema(closes, 9)
    slow = ema(closes, 21)

    markers = []
    zscore_pts = []
    window = 20
    for i in range(len(bars)):
        if i >= 22:
            if fast[i - 1] <= slow[i - 1] and fast[i] > slow[i]:
                markers.append(
                    {
                        "time": times[i],
                        "price": bars[i]["low"],
                        "label": "Py Buy",
                        "side": "LONG",
                        "color": "#26a69a",
                    }
                )
            elif fast[i - 1] >= slow[i - 1] and fast[i] < slow[i]:
                markers.append(
                    {
                        "time": times[i],
                        "price": bars[i]["high"],
                        "label": "Py Sell",
                        "side": "SHORT",
                        "color": "#ef5350",
                    }
                )
        if i >= window:
            chunk = closes[i - window + 1 : i + 1]
            mean = sum(chunk) / window
            var = sum((x - mean) ** 2 for x in chunk) / window
            std = math.sqrt(var) if var > 1e-12 else 1.0
            zscore_pts.append([times[i], round((closes[i] - mean) / std, 4)])

    return {
        "studies": [
            {
                "id": "py-ema-cross",
                "name": "Python EMA Cross (9/21)",
                "placement": "MAIN",
                "series": [
                    {
                        "key": "fast",
                        "label": "PyEMA9",
                        "color": "#22d3ee",
                        "lineWidth": 1.6,
                        "points": [[times[i], round(fast[i], 4)] for i in range(len(bars))],
                    },
                    {
                        "key": "slow",
                        "label": "PyEMA21",
                        "color": "#f472b6",
                        "lineWidth": 1.6,
                        "lineDash": [4, 3],
                        "points": [[times[i], round(slow[i], 4)] for i in range(len(bars))],
                    },
                ],
            },
            {
                "id": "py-zscore",
                "name": "Python Z-Score (20)",
                "placement": "SUB_PANE",
                "series": [
                    {
                        "key": "z",
                        "label": "Z20",
                        "color": "#a78bfa",
                        "lineWidth": 1.5,
                        "points": zscore_pts,
                    }
                ],
            },
        ],
        "markers": markers[-25:],
    }


class BridgeHandler(BaseHTTPRequestHandler):
    def _json(self, code: int, body: dict) -> None:
        raw = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        if parsed.path == "/health":
            self._json(200, {"ok": True, "bridge": "locus-python-starter"})
            return
        if parsed.path == "/symbols":
            q = (qs.get("q") or [""])[0].upper()
            catalog = [
                {
                    "id": "CRYPTO:BRIDGE:PYBTC",
                    "name": "Python Demo BTC",
                    "market": "CRYPTO",
                    "exchange": "BRIDGE",
                    "code": "PYBTC",
                    "currency": "USD",
                    "tickSize": 0.01,
                    "providerId": "bridge-crypto",
                },
                {
                    "id": "US:BRIDGE:PYSPY",
                    "name": "Python Demo SPY",
                    "market": "US",
                    "exchange": "BRIDGE",
                    "code": "PYSPY",
                    "currency": "USD",
                    "tickSize": 0.01,
                    "providerId": "bridge-us",
                },
                {
                    "id": "CN:BRIDGE:000001",
                    "name": "Python Demo 上证指数",
                    "market": "CN",
                    "exchange": "BRIDGE",
                    "code": "000001",
                    "currency": "CNY",
                    "tickSize": 0.01,
                    "providerId": "bridge-cn",
                },
            ]
            if q:
                catalog = [s for s in catalog if q in s["id"] or q in s["name"].upper()]
            self._json(200, {"symbols": catalog})
            return
        if parsed.path == "/bars":
            symbol = (qs.get("symbol") or ["CRYPTO:BRIDGE:PYBTC"])[0]
            timeframe = (qs.get("timeframe") or ["1h"])[0]
            limit = min(2000, max(10, int((qs.get("limit") or ["300"])[0])))
            self._json(200, {"bars": generate_demo_bars(symbol, timeframe, limit)})
            return
        if parsed.path == "/studies":
            symbol = (qs.get("symbol") or ["CRYPTO:BRIDGE:PYBTC"])[0]
            timeframe = (qs.get("timeframe") or ["1h"])[0]
            self._json(200, build_python_studies(symbol, timeframe))
            return
        self._json(404, {"error": "unknown endpoint"})


if __name__ == "__main__":
    print(f"[Locus Python Bridge] Listening on http://{HOST}:{PORT}")
    print("  Endpoints: /health, /symbols, /bars, /studies")
    ThreadingHTTPServer((HOST, PORT), BridgeHandler).serve_forever()
