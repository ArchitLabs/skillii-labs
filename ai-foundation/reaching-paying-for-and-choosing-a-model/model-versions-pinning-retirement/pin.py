# Which model does a name reach, and when does it retire? Asked of the API itself.
import anthropic

client = anthropic.Anthropic(max_retries=0)  # reads ANTHROPIC_API_KEY; never retries

# 1. The name you send, and the model ID the API resolves it to
for name in ["claude-opus-4-5", "claude-opus-5-5"]:
    info = client.models.retrieve(name)
    print(f"asked {name}: got {info.id}")

# 2. Each pinned ID's lifecycle stage and scheduled retirement
for model_id in ["claude-opus-5-5", "claude-opus-4-5-20251101"]:
    info = client.models.retrieve(model_id)
    retires = info.retires_at.date() if info.retires_at else None
    print(f"{model_id}: {info.lifecycle}, retires_at {retires}")

# 3. A request to a retired model fails
try:
    client.messages.create(model="claude-opus-4-1-20250805", max_tokens=16,
                           messages=[{"role": "user", "content": "Hello"}])
except anthropic.NotFoundError as error:
    print(f"claude-opus-4-1-20250805: {error.status_code} {error.body['error']['type']}")
