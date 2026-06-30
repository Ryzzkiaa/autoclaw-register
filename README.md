# ⚡ AutoClaw Auto Register Tool

Auto registration tool for [AutoClaw](https://autoclaw.z.ai) — an AI coding assistant by Z.ai (Zhipu AI).

Automates Google OAuth registration and provides access to AutoClaw's OpenAI-compatible LLM proxy with **GLM-5.2**, **GLM-5-Turbo**, and **DeepSeek-V4-Pro** models.

## Features

- 🔐 **Auto Register** — Batch register accounts via Google OAuth
- 🧪 **Test API** — Test chat completions directly from CLI
- 💰 **Check Balance** — Monitor points across all accounts
- 📋 **Account Manager** — View and manage registered accounts
- ⚙️ **Configurable** — Settings saved to `config.json`

## Requirements

- Python 3.10+
- Google Chrome installed
- Playwright

## Installation

```bash
# Clone the repo
git clone https://github.com/yourname/autoclaw-tool.git
cd autoclaw-tool

# Install dependencies
pip install playwright requests

# Install browser drivers (if needed)
playwright install
```

## Usage

```bash
python autoclaw_regist.py
```

### Interactive Menu

```
╔══════════════════════════════════════════════════════════╗
║           ⚡ AutoClaw Auto Register Tool ⚡              ║
╚══════════════════════════════════════════════════════════╝

  [1] 📝 Register Accounts
  [2] 🧪 Test API Key
  [3] 💰 Check Balance
  [4] 📋 Show Accounts
  [5] ⚙️  Settings
  [0] 🚪 Exit
```

### Register Accounts

1. Create `email.txt` with one Google email per line:
```
user1@gmail.com
user2@gmail.com
```

2. Run the script and select `[1] Register`
3. Input how many accounts to register
4. Browser opens automatically, logs into Google, and captures tokens

### Test API

Select `[2] Test API Key` to send a chat completion request. Choose from available models:

| # | Model | ID | Cost |
|---|-------|-----|------|
| 1 | GLM-5.2 (Best) | `openrouter_glm-5.2` | ~3 pts |
| 2 | GLM-5-Turbo (Cheapest) | `zai_glm-5-turbo` | 1 pt |
| 3 | Auto/DeepSeek-V4 | `zai_auto` | ~7 pts |

## Configuration

Settings are stored in `config.json`:

```json
{
  "password": "your_google_password",
  "batch_size": 1,
  "email_file": "email.txt",
  "accounts_file": "autoclaw_accounts.json",
  "tokens_file": "accesstoken.txt"
}
```

## Output Files

| File | Description |
|------|-------------|
| `autoclaw_accounts.json` | Full account data (email, tokens, balance, etc.) |
| `accesstoken.txt` | Access tokens only, one per line |
| `config.json` | Tool configuration |

## API Endpoint

AutoClaw provides an OpenAI-compatible chat completions endpoint:

```
POST https://autoglm-api.autoglm.ai/autoclaw-proxy/proxy/autoclaw/chat/completions

Headers:
  X-Authorization: Bearer <access_token>
  X-Request-Model: <model_id>

Body: Standard OpenAI chat completions format
```

> **Note:** The model is determined by the `X-Request-Model` header, not the `model` field in the request body.

## Notes

- Each new account receives bonus points upon registration
- Access tokens expire in 24 hours, refresh tokens last ~30 days
- Uses your installed Chrome browser to avoid bot detection
- All emails in `email.txt` should share the same password (configurable in Settings)
- Accounts that trigger Google security challenges may need manual intervention

## Disclaimer

This tool is for educational and research purposes only. Use responsibly and in accordance with AutoClaw's terms of service.
