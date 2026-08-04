"""Outbound operational alert dispatch."""


def dispatch_slack_alert(channel, message, severity="info"):
    """Send an operational alert notification to a chat channel."""
    return {"channel": channel, "text": "[%s] %s" % (severity.upper(), message)}
