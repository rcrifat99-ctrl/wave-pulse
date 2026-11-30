
def inspect_adapter_errors(stats):
    """Tool 1: Inspect network adapter errors and dropped packets."""
    issues = []
    recommendations = []

    if stats.get("errors_in", 0) > 0:
        issues.append("Incoming network errors detected.")
        recommendations.append(
            "Check your Wi-Fi connection and network adapter."
        )

    if stats.get("errors_out", 0) > 0:
        issues.append("Outgoing network errors detected.")
        recommendations.append(
            "Check your network connection and router."
        )

    if stats.get("dropped_in", 0) > 0:
        issues.append("Incoming packets have been dropped.")
        recommendations.append(
            "Check network congestion and Wi-Fi signal strength."
        )

    if stats.get("dropped_out", 0) > 0:
        issues.append("Outgoing packets have been dropped.")
        recommendations.append(
            "Check your network connection and router performance."
        )

    return {"issues": issues, "recommendations": recommendations}


def inspect_latency(stats):
    """Tool 2: Analyze network latency."""
    latency = stats.get("latency", {})

    if latency.get("status") != "Connected":
        return {
            "issues": ["Latency test could not connect."],
            "recommendations": ["Check your internet connection."]
        }

    value = float(latency.get("latency_ms", 0))

    if value > 150:
        return {
            "issues": ["Critical network latency detected."],
            "recommendations": ["Check your connection and network congestion."]
        }

    if value > 80:
        return {
            "issues": ["High network latency detected."],
            "recommendations": ["Check Wi-Fi signal strength and router performance."]
        }

    if value > 40:
        return {
            "issues": ["Elevated network latency detected."],
            "recommendations": ["Continue monitoring your network latency."]
        }

    return {"issues": [], "recommendations": []}


def inspect_packet_loss(stats):
    """Tool 3: Analyze packet loss."""
    packet_loss = stats.get("packet_loss", {})

    if packet_loss.get("status") != "Connected":
        return {
            "issues": ["Packet loss test could not connect."],
            "recommendations": ["Check your internet connection."]
        }

    value = float(packet_loss.get("packet_loss_percent", 0))

    if value > 5:
        return {
            "issues": ["Critical packet loss detected."],
            "recommendations": ["Check your router and network connection."]
        }

    if value > 2:
        return {
            "issues": ["High packet loss detected."],
            "recommendations": ["Investigate network congestion."]
        }

    if value > 0:
        return {
            "issues": ["Some packet loss detected."],
            "recommendations": ["Monitor your connection stability."]
        }

    return {"issues": [], "recommendations": []}


def analyze_network(stats):
    """
    Wave Pulse Local Agentic Diagnostic Agent.
    Observes, selects tools, executes them and analyzes results.
    """

    # STEP 1: Observe network statistics
    selected_tools = []

    latency = stats.get("latency", {})
    packet_loss = stats.get("packet_loss", {})

    # STEP 2: Agent decides which tools to use

    if any(stats.get(key, 0) > 0 for key in (
        "errors_in", "errors_out", "dropped_in", "dropped_out"
    )):
        selected_tools.append("inspect_adapter_errors")

    if latency.get("status") != "Connected" or float(
        latency.get("latency_ms", 0)
    ) > 40:
        selected_tools.append("inspect_latency")

    if packet_loss.get("status") != "Connected" or float(
        packet_loss.get("packet_loss_percent", 0)
    ) > 0:
        selected_tools.append("inspect_packet_loss")

    # Run baseline checks when no problems are detected
    if not selected_tools:
        selected_tools = ["inspect_latency", "inspect_packet_loss"]

    # STEP 3: Execute selected diagnostic tools
    available_tools = {
        "inspect_adapter_errors": inspect_adapter_errors,
        "inspect_latency": inspect_latency,
        "inspect_packet_loss": inspect_packet_loss
    }

    issues = []
    recommendations = []

    for tool_name in selected_tools:
        result = available_tools[tool_name](stats)
        issues.extend(result["issues"])
        recommendations.extend(result["recommendations"])

    # STEP 4: Analyze results
    if any("Critical" in issue for issue in issues):
        health = "CRITICAL"
        message = "Critical network problems detected."

    elif issues:
        health = "WARNING"
        message = "Some network issues require attention."

    else:
        health = "HEALTHY"
        message = "Your network appears to be working normally."

    if not recommendations:
        recommendations.append(
            "Continue monitoring your network performance."
        )

    # STEP 5: Generate agent report
    return {
        "agent": "Wave Pulse Local Agentic Diagnostic Agent",
        "health": health,
        "message": message,
        "issues_detected": issues,
        "recommendations": recommendations,
        "total_issues": len(issues),
        "tools_used": selected_tools,
        "decision_process": "Observe -> Plan -> Select Tools -> Execute -> Analyze -> Report",
        "activity_log": generate_activity_log(selected_tools, health)
    }

from datetime import datetime


def generate_activity_log(selected_tools, health):
    """Generate a readable activity log for the AI Agent."""

    current_time = datetime.now().strftime("%H:%M:%S")

    activity = [
        {
            "time": current_time,
            "event": "Network monitoring started"
        },
        {
            "time": current_time,
            "event": "Diagnostic tools selected: "
                     + ", ".join(selected_tools)
        },
        {
            "time": current_time,
            "event": "Network analysis completed: " + health
        }
    ]

    return activity
