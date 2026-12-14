
auth_servers = {
    "collabvm": {
        "url": "https://auth.collabvm.org",
        "session_auth": "" # Session authenticaton sent to server on auth
    }
}

log_level = "INFO"
log_directory = "./logs"

mmdb = None # MaxMind shit

auth_server = "https://auth.collabvm.org"

vms = {
    "vm0": {
        "ws_url": "wss://computernewb.com/collab-vm/vm0",
        "node": "vm0",
        "auth": auth_servers["collabvm"],
    },
    "chocovm1": {
        "ws_url": "wss://chocovm.collabvm.org/chocovm1",
        "node": "chocovm1",
        "admin_password": "",
    },
    "chocovm2": {
        "ws_url": "wss://chocovm.collabvm.org/chocovm2",
        "node": "chocovm2",
        "admin_password": "",
    },
    "vm1": {
        "ws_url": "wss://computernewb.com/collab-vm/vm1",
        "node": "vm1",
        "auth": auth_servers["collabvm"],
    },
}

diogenes = [] # filter, not the best

admins = [
        "dfu" # used on unauth only, is flaky as fuck
]

send_autostart = False
autostart_messages = [
	# array of strings
]

responses = {
    "about": "CVM-Sentry - dev by clair", # Repetitive phrases here because I am crazy and insane
}

commands = {
    "enabled": True,
    "prefix": "+",
}

snapshot_cadence = 10

