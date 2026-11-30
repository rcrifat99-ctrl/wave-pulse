# Wave Pulse

AI-Powered Network Monitoring and Diagnostic System using TCP, UDP, and Agentic AI.

## Features
- Real-time network monitoring
- Network traffic visualization
- TCP communication testing
- UDP communication testing
- Protocol statistics
- Agentic AI network diagnosis
- Network performance score

## Requirements
- Python 3.10 or newer
- pip

## Installation

Clone the repository:

git clone https://github.com/rcrifat99-ctrl/wave-pulse.git

Open the project folder:

cd wave-pulse

Create a virtual environment:

python3 -m venv .venv

Activate it:

source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## Run the Application

Open three separate terminals in the project folder.

Terminal 1:

python tcp_server.py

Terminal 2:

python udp_server.py

Terminal 3:

python -m uvicorn api:app --reload

Open in your browser:

http://127.0.0.1:8000

## Technologies
- Python
- FastAPI
- TCP
- UDP
- JavaScript
- HTML
- CSS
- Chart.js
