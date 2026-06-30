# AutoClaw OpenAI Proxy

OpenAI-compatible proxy untuk AutoClaw API dengan token rotation, load balancing, dan auto-refresh.

## Features

- ✅ **OpenAI-compatible** — Drop-in replacement untuk OpenAI API
- 🔄 **Token rotation** — Load balancing across 59 akun
- 🔁 **Auto-refresh** — Token di-refresh otomatis setiap jam
- 💊 **Health monitoring** — Track account health & auto-recovery
- 🐳 **Docker ready** — One-command deployment

## Quick Start

### Docker (Recommended)

```bash
# Build and run
docker-compose up -d

# Check logs
docker-compose logs -f

# Check health
curl http://localhost:8000/health
```

### Manual

```bash
# Install dependencies
pip install flask requests

# Run proxy
python proxy.py
```

## Usage

### OpenAI Python SDK

```python
from openai import OpenAI

client = OpenAI(
    api_key="dummy",  # Any string works
    base_url="http://localhost:8000/v1"
)

response = client.chat.completions.create(
    model="gpt-4",  # Maps to openrouter_glm-5.2
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print(response.choices[0].message.content)
```

### cURL

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer dummy" \
  -d '{
    "model": "gpt-4",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

## Model Mapping

| OpenAI Model | AutoClaw Model | Cost | Notes |
|--------------|----------------|------|-------|
| `gpt-4` | `openrouter_glm-5.2` | ~3 pts | Best quality, GLM-5.2 asli |
| `gpt-4-turbo` | `openrouter_glm-5.2` | ~3 pts | Same as gpt-4 |
| `gpt-4o` | `openrouter_glm-5.2` | ~3 pts | Same as gpt-4 |
| `gpt-3.5-turbo` | `zai_glm-5-turbo` | ~1 pt | Cheapest |
| `gpt-4o-mini` | `zai_glm-5-turbo` | ~1 pt | Same as 3.5 |

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/chat/completions` | POST | Chat completions (OpenAI-compatible) |
| `/v1/models` | GET | List available models |
| `/health` | GET | Health check & stats |
| `/` | GET | Service info |

## Health Check Response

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

## Configuration

Edit `proxy.py` untuk customize:

```python
# Token refresh interval (default: 1 hour)
REFRESH_INTERVAL = 3600

# Model mapping
MODEL_MAP = {
    "gpt-4": "openrouter_glm-5.2",
    "gpt-3.5-turbo": "zai_glm-5-turbo",
}
```

## Architecture

```
Client (OpenAI SDK)
    ↓
Proxy (Flask)
    ├─ Token Rotation (Round-robin, least recently used)
    ├─ Health Monitoring (Auto-mark failed accounts)
    ├─ Auto-refresh (Background thread, every 1h)
    └─ Load Balancing (59 accounts)
    ↓
AutoClaw API (autoglm-api.autoglm.ai)
```

## Docker Commands

```bash
# Build
docker-compose build

# Start
docker-compose up -d

# Stop
docker-compose down

# Restart
docker-compose restart

# Logs
docker-compose logs -f

# Update accounts (live reload via volume mount)
# Edit autoclaw_accounts.json, then:
docker-compose restart
```

## Capacity

- **Total accounts:** 59
- **Balance per account:** ~2300 pts
- **Total balance:** ~135,700 pts
- **Estimated requests** (with gpt-4 @ 3pts): ~45,000 requests

## Notes

- Token di-refresh otomatis setiap jam
- Account yang gagal 3x akan di-mark unhealthy
- Unhealthy accounts akan di-recover di refresh cycle berikutnya
- `autoclaw_accounts.json` di-update otomatis saat token refresh
- Docker volume mount memungkinkan hot-reload accounts

## Troubleshooting

**No healthy accounts available:**
```bash
# Check health
curl http://localhost:8000/health

# Restart to trigger recovery
docker-compose restart
```

**Token expired:**
- Token akan di-refresh otomatis
- Retry request setelah 1-2 detik

**Rate limiting:**
- Proxy sudah load-balance across 59 akun
- Kalau masih kena limit, tambah delay antar request
