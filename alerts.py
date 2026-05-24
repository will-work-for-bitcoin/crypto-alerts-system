#!/usr/bin/env python3
"""
Crypto Alerts System - Real-time price alerts and notifications
Monitors multiple assets and sends alerts when conditions are met

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
import time
from datetime import datetime

ALERTS = [
    {"symbol": "BTC", "above": 80000, "below": 70000},
    {"symbol": "ETH", "above": 3000, "below": 2000},
    {"symbol": "SOL", "above": 100, "below": 60},
]

def check_price(symbol):
    """Check current price"""
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={symbol.lower()}&vs_currencies=usd"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=10) as response:
        data = json.loads(response.read())
        return data[symbol.lower()]['usd']

def check_alerts():
    """Check all alerts"""
    triggered = []
    for alert in ALERTS:
        try:
            price = check_price(alert['symbol'])
            if 'above' in alert and price > alert['above']:
                triggered.append(f"🔔 {alert['symbol']} ABOVE ${alert['above']:,.2f} → ${price:,.2f}")
            elif 'below' in alert and price < alert['below']:
                triggered.append(f"🔔 {alert['symbol']} BELOW ${alert['below']:,.2f} → ${price:,.2f}")
        except Exception as e:
            print(f"Error checking {alert['symbol']}: {e}", file=sys.stderr)
    return triggered

def display_alerts():
    """Display active alerts"""
    print("=" * 70)
    print("CRYPTO ALERTS SYSTEM")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    print(f"\nActive Alerts:")
    for alert in ALERTS:
        print(f"  {alert['symbol']}: above ${alert.get('above', 'N/A'):,.2f}, below ${alert.get('below', 'N/A'):,.2f}")
    
    print(f"\nChecking prices...")
    triggered = check_alerts()
    
    if triggered:
        print("\n🚨 ALERTS TRIGGERED:")
        for t in triggered:
            print(f"  {t}")
    else:
        print("\n✅ No alerts triggered at this time")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    display_alerts()

if __name__ == "__main__":
    main()
