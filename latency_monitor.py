import subprocess
import re

def check_latency(host="1.1.1.1"):
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "2000", host],
            capture_output=True,
            text=True,
            timeout=3
        )

        if result.returncode == 0:
            match = re.search(r"time[=<]([\d.]+)\s*ms", result.stdout)

            if match:
                latency = float(match.group(1))
                return {
                    "status": "Connected",
                    "latency_ms": latency
                }

        return {
            "status": "Disconnected",
            "latency_ms": None
        }

    except Exception:
        return {
            "status": "Error",
            "latency_ms": None
        }


if __name__ == "__main__":
    result = check_latency()
    print("NetGuardian AI - Latency Monitor")
    print("--------------------------------")
    print("Status:", result["status"])
    print("Latency:", result["latency_ms"], "ms")