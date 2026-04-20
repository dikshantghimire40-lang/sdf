import requests
import time
import threading
from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# ========== CONFIGURATION ==========
# URLs to keep awake (add all your Render URLs here)
URLS_TO_KEEP_AWAKE = [
    "https://sdf-ommd.onrender.com/",
    "",
    "",
    "https://xfsfd.onrender.com/",
    # Add your current script's URL here too if deployed
]

# Interval in seconds (30 seconds as requested)
PING_INTERVAL = 30

# Headers for requests
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
# ========== END CONFIGURATION ==========

def ping_url(url):
    """Send a GET request to keep the URL active"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        print(f"✅ {time.strftime('%H:%M:%S')} - {url} - Status: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ {time.strftime('%H:%M:%S')} - {url} - Error: {e}")
        return False

def keep_alive_loop():
    """Continuous loop to ping all URLs every PING_INTERVAL seconds"""
    print(f"🔄 Starting keep-alive pinger every {PING_INTERVAL} seconds...")
    
    while True:
        print(f"\n📡 Ping cycle starting at {time.strftime('%H:%M:%S')}")
        
        for url in URLS_TO_KEEP_AWAKE:
            if url and url.strip():
                ping_url(url.strip())
        
        print(f"💤 Sleeping for {PING_INTERVAL} seconds until next cycle...")
        time.sleep(PING_INTERVAL)

@app.route("/", methods=["GET", "POST"])
def home():
    """Simple endpoint to respond to pings"""
    return "OK - I'm alive!"

@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return {"status": "alive", "timestamp": time.time()}

if __name__ == "__main__":
    # Start the keep-alive pinger in a background thread
    pinger_thread = threading.Thread(target=keep_alive_loop, daemon=True)
    pinger_thread.start()
    
    # Start Flask server
    print("🚀 Starting Flask server on port 5058...")
    app.run(host='0.0.0.0', port=5058, debug=False)
