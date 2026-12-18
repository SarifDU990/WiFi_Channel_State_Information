import argparse
import re
import socket
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CSI Mobile Transmitter</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 460px; margin: 40px auto; padding: 16px; text-align: center; background: #0f172a; color: #f8fafc; }
  button { font-size: 1.2rem; padding: 14px 28px; border: none; border-radius: 10px; cursor: pointer; margin: 10px 6px; font-weight: 600; }
  #startBtn { background: #22c55e; color: #052e16; }
  #stopBtn { background: #ef4444; color: #fff; }
  .card { background: #1e293b; padding: 18px; border-radius: 12px; margin-top: 16px; }
  input[type=range] { width: 100%; }
  .stat { font-size: 1.1rem; margin: 8px 0; color: #93c5fd; }
</style>
</head>
<body>
  <h2>CSI Mobile Transmitter (TX)</h2>
  <p>Keep this phone 2-3 meters from the ESP32 and keep the screen awake while recording.</p>
  <div class="card">
    <label>Target Rate: <span id="rateLabel">40</span> Hz</label>
    <input id="rateSlider" type="range" min="10" max="60" value="40"
           oninput="document.getElementById('rateLabel').textContent=this.value">
    <div>
      <button id="startBtn" onclick="startTx()">Start TX</button>
      <button id="stopBtn" onclick="stopTx()">Stop TX</button>
    </div>
    <div class="stat" id="status">Status: Idle</div>
    <div class="stat" id="count">Packets sent: 0</div>
  </div>

<script>
let timer = null;
let sent = 0;
let inFlight = 0;
const pad = "X".repeat(256);

function sendOne() {
  if (!timer || inFlight > 4) return;
  inFlight++;
  fetch("/ping?n=" + (++sent) + "&t=" + Date.now() + "&p=" + pad, { cache: "no-store" })
    .catch(() => {})
    .finally(() => {
      inFlight--;
      if (sent % 10 === 0) {
        document.getElementById("count").textContent = "Packets sent: " + sent;
      }
    });
}

function startTx() {
  if (timer) return;
  const hz = parseInt(document.getElementById("rateSlider").value, 10) || 40;
  document.getElementById("status").textContent = "Status: Transmitting (" + hz + " Hz)";
  timer = setInterval(sendOne, Math.max(10, Math.round(1000 / hz)));
}

function stopTx() {
  if (timer) {
    clearInterval(timer);
    timer = null;
  }
  document.getElementById("status").textContent = "Status: Stopped";
  document.getElementById("count").textContent = "Packets sent: " + sent;
}
</script>
</body>
</html>
"""


def get_lan_ip():
    """Return the local Wi-Fi IPv4 address used to reach the router."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.168.0.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()


def lookup_mac_from_arp(ip_addr):
    """Look up a LAN client's MAC address from Windows ARP cache."""
    try:
        out = subprocess.check_output(["arp", "-a", ip_addr], text=True, timeout=2)
        match = re.search(r"([0-9a-fA-F]{2}(?:-[0-9a-fA-F]{2}){5})", out)
        if match:
            return match.group(1).replace("-", ":").upper()
    except (subprocess.SubprocessError, OSError):
        pass
    return None


class MobileTxState:
    """Thread-safe counters and MAC tracking for connected mobile clients."""

    def __init__(self):
        self.lock = threading.Lock()
        self.seen_ips = set()
        self.ping_count = 0
        self.window_count = 0
        self.last_report = time.time()


def make_handler(state):
    """Build an HTTP request handler bound to shared MobileTxState."""

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            return  # Keep terminal output clean

        def _track_client(self):
            client_ip = self.client_address[0]
            first_seen = False
            with state.lock:
                if client_ip not in state.seen_ips:
                    state.seen_ips.add(client_ip)
                    first_seen = True

            if first_seen and client_ip not in ("127.0.0.1", "::1"):
                mac = lookup_mac_from_arp(client_ip)
                print(f"\n[Mobile Connected] IP={client_ip} | MAC={mac or 'Unknown (check arp -a)'}", flush=True)
                if mac:
                    print("Run in a second terminal to record labelled CSI:", flush=True)
                    print(
                        f"  python csi_collect.py --activity empty --mac {mac} --length 0 --hz 0 --duration 15",
                        flush=True,
                    )

        def do_GET(self):
            self._track_client()
            if self.path.startswith("/ping"):
                with state.lock:
                    state.ping_count += 1
                    state.window_count += 1
                    now = time.time()
                    if now - state.last_report >= 2.0:
                        hz = state.window_count / (now - state.last_report)
                        print(f"[Mobile TX] Incoming requests: {hz:.1f} Hz (total: {state.ping_count})", flush=True)
                        state.window_count = 0
                        state.last_report = now
                self.send_response(200)
                self.send_header("Content-Type", "text/plain")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(b"ok")
                return

            body = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def main():
    parser = argparse.ArgumentParser(description="HTTP server for Mobile Phone Wi-Fi CSI Transmitter.")
    parser.add_argument("--port", type=int, default=8000, help="HTTP port to listen on (default: 8000)")
    args = parser.parse_args()

    lan_ip = get_lan_ip()
    state = MobileTxState()
    server = ThreadingHTTPServer(("0.0.0.0", args.port), make_handler(state))

    print("=== Mobile TX Server Started ===")
    print(f"1. Connect your mobile to the same Wi-Fi (Sharif....)")
    print(f"2. Open in mobile browser: http://{lan_ip}:{args.port}")
    print(f"3. Tap 'Start TX' on your phone, then run csi_collect.py in another terminal.")
    print("Press Ctrl+C to stop.\n", flush=True)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nMobile TX server stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
