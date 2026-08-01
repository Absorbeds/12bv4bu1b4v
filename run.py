import os
from dotenv import load_dotenv
from e2b import Sandbox

load_dotenv()

sandbox = Sandbox.create(
    "vscode",
    timeout=300,
    lifecycle={
        "on_timeout": "pause",
        "auto_resume": True,
    },
)

host = sandbox.get_host(8181)
print(f"VS Code running at: https://{host}")
print("Press Ctrl+C to stop")

try:
    while True:
        pass
except KeyboardInterrupt:
    sandbox.kill()
    print("Sandbox stopped.")
