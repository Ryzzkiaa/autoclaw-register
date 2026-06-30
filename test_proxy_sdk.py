#!/usr/bin/env python3
"""Test proxy with OpenAI SDK"""

from openai import OpenAI

# Initialize client pointing to proxy
client = OpenAI(
    api_key="dummy",  # Any string works
    base_url="http://localhost:8070/v1",
)

print("Testing AutoClaw Proxy with OpenAI SDK\n")
print("=" * 60)

# Test 1: Simple chat
print("\n[Test 1] Simple chat with gpt-4")
print("-" * 60)
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "What is 2+2? Answer in one word."}],
)
print(f"Response: {response.choices[0].message.content}")
print(f"Model: {response.model}")

# Test 2: Chat with gpt-3.5-turbo (cheaper)
print("\n[Test 2] Chat with gpt-3.5-turbo")
print("-" * 60)
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Say 'OK' if you work"}],
)
print(f"Response: {response.choices[0].message.content}")

# Test 3: List models
print("\n[Test 3] List available models")
print("-" * 60)
models = client.models.list()
for model in models.data:
    print(f"  - {model.id}")

print("\n" + "=" * 60)
print("All tests passed! ✅")
