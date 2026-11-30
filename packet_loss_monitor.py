
import subprocess
import re

def check_packet_loss(host="1.1.1.1", count=10):
    try:
        result = subprocess.run(
            ["ping", "-c", str(count), host],
            capture_output=True,
            text=True,
            timeout=20
        )

        match = re.search(r"([\d.]+)% packet loss", result.stdout)

        if match:
            packet_loss = float(match.group(1))

            return {
                "status": "Connected",
                "packet_loss_percent": packet_loss,
                "packets_sent": count
            }

        return {
            "status": "Error",
            "packet_loss_percent": None,
            "packets_sent": count
        }

    except Exception as error:
        return {
            "status": "Error",
            "packet_loss_percent": None,
            "message": str(error)
        }


if __name__ == "__main__":
    report = check_packet_loss()

    print("NetGuardian AI - Packet Loss Monitor")
    print("------------------------------------")
    print("Status:", report["status"])
    print("Packet Loss:", report["packet_loss_percent"], "%")
