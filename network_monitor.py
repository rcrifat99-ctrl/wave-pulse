
import psutil
import time
from latency_monitor import check_latency
from packet_loss_monitor import check_packet_loss
def get_network_stats():
    stats = psutil.net_io_counters()

    return {
        "latency": check_latency(),
        "packet_loss": check_packet_loss(),
        "bytes_sent": stats.bytes_sent,
        "bytes_received": stats.bytes_recv,
        "packets_sent": stats.packets_sent,
        "packets_received": stats.packets_recv,
        "errors_in": stats.errin,
        "errors_out": stats.errout,
        "dropped_in": stats.dropin,
        "dropped_out": stats.dropout
    }


if __name__ == "__main__":
    print("NetGuardian AI - Real-Time Network Monitor")
    print("------------------------------------------")

    previous_stats = get_network_stats()
    previous_time = time.monotonic()

    while True:
        time.sleep(1)

        current_stats = get_network_stats()
        current_time = time.monotonic()

        elapsed = current_time - previous_time

        upload_speed = (
            (current_stats["bytes_sent"] - previous_stats["bytes_sent"])
            * 8 / elapsed / 1_000_000
        )

        download_speed = (
            (current_stats["bytes_received"] - previous_stats["bytes_received"])
            * 8 / elapsed / 1_000_000
        )

        print("\nReal-Time Network Speed:")
        print(f"Upload Speed: {upload_speed:.2f} Mbps")
        print(f"Download Speed: {download_speed:.2f} Mbps")

        print("\nNetwork Statistics:")
        print("Packets Sent:", current_stats["packets_sent"])
        print("Packets Received:", current_stats["packets_received"])
        print("Incoming Errors:", current_stats["errors_in"])
        print("Outgoing Errors:", current_stats["errors_out"])

        previous_stats = current_stats
        previous_time = current_time
