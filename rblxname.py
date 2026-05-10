import requests
import random
import string
import time

CHARS = string.ascii_lowercase + string.digits + "_"

WEBHOOK_URL = "https://discord.com/api/webhooks/1502718329381715998/a88MsHxUF2ufxbL0jS1089NZ7gr-F_gT0Sku22w18LJva0FQ0yb56pbtZ1Nq4QD9kfQs"

def generate_username():
    while True:
        name = "".join(random.choice(CHARS) for _ in range(4))

        # Geen underscore aan begin/eind
        if name[0] == "_" or name[-1] == "_":
            continue

        # Max 1 underscore
        if name.count("_") > 1:
            continue

        return name


def send_webhook(username):
    data = {
        "content": f"✅ FREE ROBLOX USERNAME FOUND: `{username}`"
    }

    try:
        requests.post(WEBHOOK_URL, json=data, timeout=10)
    except:
        print("Webhook failed")


def check_username(username):
    url = "https://users.roblox.com/v1/usernames/users"

    payload = {
        "usernames": [username],
        "excludeBannedUsers": False
    }

    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)

        if response.status_code != 200:
            print(f"[{response.status_code}] Error checking {username}")
            return

        data = response.json()

        # Username bestaat NIET = beschikbaar
        if len(data["data"]) == 0:
            print(f"✅ AVAILABLE: {username}")

            # Naar Discord sturen
            send_webhook(username)

        else:
            print(f"❌ TAKEN: {username}")

    except Exception as e:
        print(f"ERROR: {e}")


print("Roblox username checker gestart...\n")

while True:
    username = generate_username()

    check_username(username)

    # Delay tegen rate limits
    time.sleep(0.5)