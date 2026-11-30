
import socket
import time

HOST = "127.0.0.1"
PORT = 9002

# Create UDP Socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("=" * 45)
print("       NetGuardian AI - UDP Client")
print("=" * 45)

print("Protocol: UDP")
print("Sending 10 packets...\n")

# Send 10 packets
for i in range(1, 11):

    message = f"NetGuardian UDP Packet Number {i}"

    client.sendto(message.encode("utf-8"), (HOST, PORT))

    print(f"Sent: {message}")

    time.sleep(0.1)

print("\nAll 10 packets sent successfully!")

client.close()
