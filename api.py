
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from network_monitor import get_network_stats
from ai_agent import analyze_network
import socket
app = FastAPI(
    title="Wave Pulse",
    description="AI Powered Network Monitoring and Diagnostic System",
    version="1.0"
)
protocol_stats = {
    "tcp": {
        "sent": 0,
        "received": 0,
        "failed": 0
    },
    "udp": {
        "sent": 0,
        "received": 0,
        "failed": 0
    }
}
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/network")
def network():
    return get_network_stats()


@app.get("/ai-analysis")
def ai_analysis():
    stats = get_network_stats()
    report = analyze_network(stats)

    return report

@app.get("/tcp-test")
def tcp_test():
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(3)

        client.connect(("127.0.0.1", 9001))

        message = "Hello Wave Pulse!"
        client.sendall(message.encode("utf-8"))
        protocol_stats["tcp"]["sent"] += 1

        response = client.recv(1024).decode("utf-8")
        protocol_stats["tcp"]["received"] += 1

        client.close()

        return {
            "protocol": "TCP",
            "status": "Connected",
            "message_sent": message,
            "server_response": response
        }

    except Exception as error:
        protocol_stats["tcp"]["failed"] += 1

        return {
            "protocol": "TCP",
            "status": "Disconnected",
            "error": str(error)
        }

    

@app.get("/udp-test")
def udp_test():
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        client.settimeout(3)

        message = "Hello Wave Pulse UDP!"
        client.sendto(message.encode("utf-8"), ("127.0.0.1", 9002))
        protocol_stats["udp"]["sent"] += 1

        response, address = client.recvfrom(1024)
        protocol_stats["udp"]["received"] += 1

        client.close()

        return {
            "protocol": "UDP",
            "status": "Successful",
            "message_sent": message,
            "server_response": response.decode("utf-8")
        }

    except Exception as error:
        protocol_stats["udp"]["failed"] += 1

        return {
            "protocol": "UDP",
            "status": "Failed",
            "error": str(error)
        }

@app.get("/protocol-stats")
def protocol_statistics():
    return {
        "tcp": protocol_stats["tcp"],
        "udp": protocol_stats["udp"],
        "total_sent": (
            protocol_stats["tcp"]["sent"] +
            protocol_stats["udp"]["sent"]
        ),
        "total_received": (
            protocol_stats["tcp"]["received"] +
            protocol_stats["udp"]["received"]
        ),
        "total_failed": (
            protocol_stats["tcp"]["failed"] +
            protocol_stats["udp"]["failed"]
        )
    }
