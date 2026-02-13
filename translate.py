from openai import OpenAI


# Default configuration
config = {
    "api_key": None,  # None means use env var OPENAI_API_KEY
    "base_url": None, # None means default OpenAI URL
    "model": "gpt-4o-mini"
}

_client = None

def get_client():
    global _client
    if _client is None:
        _client = OpenAI(
            api_key=config["api_key"],
            base_url=config["base_url"]
        )
    return _client

def setup_client(api_key=None, base_url=None, model=None):
    global _client
    if api_key: config["api_key"] = api_key
    if base_url: config["base_url"] = base_url
    if model: config["model"] = model
    # Force re-initialization
    _client = None

def translate(text: str) -> str:
    client = get_client()
    r = client.chat.completions.create(
        model=config["model"],
        messages=[
            {"role":"system","content":"You are a professional technical translator. Translate accurately into natural Japanese."},
            {"role":"user","content":text}
        ],
        temperature=0.1
    )
    return r.choices[0].message.content.strip()
