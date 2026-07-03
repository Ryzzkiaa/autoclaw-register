# AutoClaw Auto Register & OpenAI Proxy

Complete automation tool untuk AutoClaw (AI coding assistant by Zhipu AI) - batch registration + OpenAI-compatible proxy.

## 📦 Components

1. **Auto Register** (`autoclaw_regist.py`) - Batch Google OAuth registration
2. **OpenAI Proxy** (`proxy.py`) - OpenAI-compatible API proxy dengan token rotation
3. **Docker Setup** - One-command deployment

---

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Start proxy
docker-compose up -d

# Check health
curl http://localhost:8070/health

# View logs
docker-compose logs -f
```

### Option 2: Manual

```bash
# Install dependencies
pip install flask requests playwright

# Run proxy
python proxy.py
```

---

## 📊 Current Status

- **Total accounts:** 59
- **Balance per account:** ~2,300 pts
- **Total balance:** ~135,700 pts
- **Estimated capacity:** ~45,000 requests (with gpt-4 @ 3pts/request)

---

## 🔧 Usage

### OpenAI Python SDK

```python
from openai import OpenAI

client = OpenAI(
    api_key="dummy",  # Any string works
    base_url="http://localhost:8070/v1"
)

response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

### cURL

```bash
curl http://localhost:8070/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer dummy" \
  -d '{
    "model": "gpt-4",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### LiteLLM / OpenAI CLI

```bash
# Set environment
export OPENAI_API_KEY="dummy"
export OPENAI_API_BASE="http://localhost:8070/v1"

# Use any OpenAI-compatible tool
```

---

## 🎯 Model Mapping

| OpenAI Model | AutoClaw Model | Cost | Quality |
|--------------|----------------|------|---------|
| `gpt-4` | `openrouter_glm-5.2` | ~3 pts | ⭐⭐⭐ Best (GLM-5.2 asli) |
| `gpt-4-turbo` | `openrouter_glm-5.2` | ~3 pts | ⭐⭐⭐ Best |
| `gpt-4o` | `openrouter_glm-5.2` | ~3 pts | ⭐⭐⭐ Best |
| `gpt-3.5-turbo` | `zai_glm-5-turbo` | ~1 pt | ⭐⭐ Cheapest |
| `gpt-4o-mini` | `zai_glm-5-turbo` | ~1 pt | ⭐⭐ Cheapest |

**Recommendation:** Use `gpt-4` untuk kualitas terbaik (GLM-5.2 asli by Z.ai)

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/chat/completions` | POST | Chat completions (OpenAI-compatible) |
| `/v1/models` | GET | List available models |
| `/health` | GET | Health check & account stats |
| `/` | GET | Service info |

---

## ⚙️ Features

### Proxy Features

- ✅ **OpenAI-compatible** - Drop-in replacement untuk OpenAI API
- 🔄 **Token rotation** - Round-robin load balancing across 59 akun
- 🔁 **Auto-refresh** - Token di-refresh otomatis setiap jam
- 💊 **Health monitoring** - Track account health, auto-recovery
- 🐳 **Docker ready** - Container dengan healthcheck
- 📊 **Balance tracking** - Monitor points consumption

### Registration Tool Features

- 🔐 **Auto OAuth** - Playwright-based Google login automation
- 📦 **Batch processing** - Register multiple accounts sekaligus
- 💾 **State management** - Auto-save tokens & balance
- 🧪 **API testing** - Built-in chat completion test
- ⚙️ **Configurable** - Settings saved to config.json

---

## 📁 File Structure

```
autoclaw-register/
├── autoclaw_regist.py          # Registration tool (interactive CLI)
├── proxy.py                     # OpenAI proxy server
├── test_autoclaw.py             # API test script
├── test_proxy_sdk.py            # Proxy test with OpenAI SDK
├── config.json                  # Registration config
├── email.txt                    # Email list untuk register
├── autoclaw_accounts.json       # Account database (59 accounts)
├── accesstoken.txt              # Token list (1 per line)
├── Dockerfile                   # Docker image definition
├── docker-compose.yml           # Docker Compose config
├── PROXY_README.md             # Detailed proxy docs
└── README.md                   # This file
```

---

## 🐳 Docker Commands

```bash
# Build & start
docker-compose up -d

# Stop
docker-compose down

# Restart (after updating accounts)
docker-compose restart

# View logs
docker-compose logs -f

# Check container health
docker ps | grep autoclaw

# Shell into container
docker exec -it autoclaw-proxy bash
```

---

## 🔍 Health Check

```bash
curl http://localhost:8070/health
```

Response:
```json
{
  "status": "healthy",
  "accounts": {
    "total": 59,
    "healthy": 59,
    "unhealthy": 0
  },
  "total_balance": 135700
}
```

---

## 🛠️ Registration Tool

### Setup New Accounts

1. Create `email.txt` with one email per line
2. Set password in `config.json`
3. Run registration tool:

```bash
python autoclaw_regist.py
```

Menu:
```
[1] 📝 Register Accounts    - Auto-register dari email.txt
[2] 🧪 Test API Key         - Test chat completion
[3] 💰 Check Balance        - Check semua account balance
[4] 📋 Show Accounts        - List registered accounts
[5] ⚙️  Settings            - Edit password, batch size, files
```

---

## 📊 Cost Estimation

### Per Account (2,300 pts)

| Model | Requests per Account |
|-------|---------------------|
| `gpt-4` (~3 pts) | ~766 requests |
| `gpt-3.5-turbo` (~1 pt) | ~2,300 requests |

### Total Capacity (59 accounts, 135,700 pts)

| Model | Total Requests |
|-------|---------------|
| `gpt-4` | ~45,000 requests |
| `gpt-3.5-turbo` | ~135,000 requests |

---

## 🔐 Security Notes

- Token di-refresh otomatis setiap jam
- Access token TTL: 24 jam
- Refresh token TTL: ~30 hari
- `autoclaw_accounts.json` berisi sensitive data (gitignore)

---

## ⚠️ Important Notes

1. **Model substitution** - `zai_auto` sebenarnya DeepSeek-V4 (mahal), bukan GLM. Gunakan `openrouter_glm-5.2` untuk GLM asli.
2. **Stream required** - DeepSeek models fail on `stream: false`, proxy auto-force `stream: true`.
3. **Header case-sensitive** - LLM proxy pakai `X-Authorization`, wallet API pakai `authorization` (lowercase).
4. **Load balancing** - Proxy menggunakan round-robin dengan least-recently-used.
5. **Auto-recovery** - Account yang gagal 3× di-mark unhealthy, di-recover saat token refresh cycle.

---

## 🧪 Testing

```bash
# Test API directly
python test_autoclaw.py

# Test proxy with OpenAI SDK
python test_proxy_sdk.py

# Test with cURL
curl http://localhost:8070/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-4","messages":[{"role":"user","content":"Hi"}]}'
```

---

## 📚 API Documentation

Detailed proxy documentation: [PROXY_README.md](PROXY_README.md)

AutoClaw API internals: See code comments in `proxy.py`

---

## 🐛 Troubleshooting

### "No healthy accounts available"

```bash
# Check health
curl http://localhost:8070/health

# Restart to trigger recovery
docker-compose restart
```

### Token expired

- Token akan di-refresh otomatis
- Retry request setelah 1-2 detik

### Port already in use

Edit `docker-compose.yml` dan `proxy.py` untuk ubah port (default: 8070)

---

## 📝 License

Educational and research purposes only. Use responsibly and in accordance with AutoClaw's terms of service.

---

## 🎉 Credits

- **AutoClaw** by Z.ai (Zhipu AI)
- **Models:** GLM-5.2, GLM-5-Turbo, DeepSeek-V4-Pro
- **Automation:** Playwright, Flask, OpenAI SDK
