raw_logs = [
    {"ip": " 192.168.1.1 ", "user": "alice", "timestamp": 162000},
    {"ip": "10.0.0.5", "user": "bob", "timestamp": 162005},
    {"ip": "192.168.1.1", "user": "alice", "timestamp": 162010},
    {"ip": "  10.0.0.5 ", "user": "bob", "timestamp": 162015},
    {"ip": "172.16.0.1", "user": "charlie", "timestamp": 162020},
]

blacklist: set[str] = {"10.0.0.5", "10.0.0.1"}

def get_unique_ips(logs: list[dict]) -> set[str]:
    return {log["ip"].strip() for log in logs}

def get_latest_timestamps(logs: list[dict]) -> dict[str, int]:
    return {log["user"] : log["timestamp"] for log in logs}

def get_clean_logs(logs: list[dict], blacklist_ips: set[str]) -> list[dict]:
    return [log for log in logs if log["ip"].strip() not in blacklist_ips]
