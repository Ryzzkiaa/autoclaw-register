#!/usr/bin/env python3
"""
Test AutoClaw API:
1. Refresh tokens yang expired
2. Check balance
3. Test chat completion dengan openrouter_glm-5.2
"""

import requests
import hashlib
import uuid
import time
import json
import sys

# Constants
APP_ID = "100003"
APP_KEY = "38d2391985e2369a5fb8227d8e6cd5e5"
BASE_URL = "https://autoglm-api.autoglm.ai"
PROXY_URL = f"{BASE_URL}/autoclaw-proxy/proxy/autoclaw"


def generate_sign(timestamp):
    raw = f"{APP_ID}&{timestamp}&{APP_KEY}"
    return hashlib.md5(raw.encode()).hexdigest()


def get_auth_headers():
    ts = str(int(time.time()))
    return {
        "accept": "*/*",
        "content-type": "application/json",
        "origin": "https://autoclaw.z.ai",
        "referer": "https://autoclaw.z.ai/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "x-auth-appid": APP_ID,
        "x-auth-timestamp": ts,
        "x-auth-sign": generate_sign(ts),
        "x-product": "autoclaw",
        "x-version": "1.10.0",
        "x-tm": "web",
        "x-channel": "official",
        "x-client-type": "web",
        "x-trace-id": str(uuid.uuid4()),
        "x-lang": "zh-CN",
    }


def refresh_token(device_id, refresh_tok):
    """Refresh access token"""
    url = f"{BASE_URL}/userapi/v1/refresh"
    body = {
        "source_id": "web",
        "device_id": device_id,
        "refresh_token": refresh_tok.replace("Bearer ", ""),
    }
    try:
        resp = requests.post(url, json=body, headers=get_auth_headers(), timeout=15)
        data = resp.json()
        if data.get("code") == 0:
            return data["data"]["access_token"], data["data"]["refresh_token"]
    except Exception as e:
        print(f"  [!] Refresh error: {e}")
    return None, None


def get_wallet_balance(access_token):
    """Get wallet balance"""
    url = f"{BASE_URL}/agent-assetmgr/api/v2/wallets?biz_app_id=autoclaw"
    headers = get_auth_headers()
    headers["authorization"] = access_token  # lowercase!
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        data = resp.json()
        if data.get("code") == 0:
            return data["data"].get("total_balance", 0)
    except:
        pass
    return None


def test_chat(
    access_token,
    model="openrouter_glm-5.2",
    prompt="Hello! What model are you? Reply in 1 sentence.",
):
    """Test chat completion"""
    ts = str(int(time.time()))
    headers = {
        "Content-Type": "application/json",
        "X-Authorization": access_token,
        "X-Request-Id": str(uuid.uuid4()),
        "X-Request-Model": model,
        "X-Auth-Appid": APP_ID,
        "X-Auth-Timestamp": ts,
        "X-Auth-Sign": generate_sign(ts),
        "X-Product": "autoclaw",
        "X-Version": "1.10.0",
        "X-Tm": "web",
        "X-Trace-Id": str(uuid.uuid4()),
    }
    body = {
        "model": "x",
        "messages": [{"role": "user", "content": prompt}],
        "stream": True,
        "temperature": 0.7,
    }

    try:
        resp = requests.post(
            f"{PROXY_URL}/chat/completions",
            json=body,
            headers=headers,
            stream=True,
            timeout=30,
        )
        if resp.status_code != 200:
            return None, f"HTTP {resp.status_code}: {resp.text[:200]}"

        full_response = ""
        for line in resp.iter_lines():
            if line:
                line = line.decode("utf-8")
                if line.startswith("data: "):
                    data = line[6:]
                    if data == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data)
                        delta = chunk["choices"][0].get("delta", {})
                        content = delta.get("content", "")
                        if content:
                            print(content, end="", flush=True)
                            full_response += content
                    except:
                        pass
        print()
        return full_response, None
    except Exception as e:
        return None, str(e)


def main():
    print("\n" + "=" * 60)
    print("  AutoClaw API Test")
    print("=" * 60 + "\n")

    # Load accounts
    with open("autoclaw_accounts.json", "r") as f:
        accounts = json.load(f)

    print(f"Loaded {len(accounts)} accounts\n")

    # Test first 3 accounts
    test_count = min(3, len(accounts))

    for i in range(test_count):
        acc = accounts[i]
        email = acc["email"]
        device_id = acc["device_id"]
        access_token = acc["access_token"]
        refresh_tok = acc["refresh_token"]

        print(f"[{i + 1}/{test_count}] Testing: {email}")
        print(f"  ├─ Refreshing token...")

        new_access, new_refresh = refresh_token(device_id, refresh_tok)

        if not new_access:
            print(f"  └─ ✖ Refresh failed\n")
            continue

        # Update token
        acc["access_token"] = new_access
        acc["refresh_token"] = new_refresh
        access_token = new_access

        print(f"  ├─ ✓ Token refreshed")

        # Check balance
        balance = get_wallet_balance(access_token)
        if balance is not None:
            acc["balance"] = balance
            print(f"  ├─ Balance: {balance} pts")

        # Test chat
        print(f"  ├─ Testing chat (openrouter_glm-5.2)...")
        print(f"  ├─ Response: ", end="")
        result, error = test_chat(
            access_token,
            model="openrouter_glm-5.2",
            prompt="What model are you? Reply in 1 short sentence.",
        )

        if error:
            print(f"\n  └─ ✖ Error: {error}\n")
        else:
            print(f"  └─ ✓ Success!\n")

    # Save updated accounts
    with open("autoclaw_accounts.json", "w") as f:
        json.dump(accounts, f, indent=2, ensure_ascii=False)

    print("=" * 60)
    print("  Updated tokens saved to autoclaw_accounts.json")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
