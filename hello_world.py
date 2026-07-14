# 動作確認
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-sonnet-4-5",  # 受講時点の最新モデル名をドキュメントで確認
    max_tokens=100,
    messages=[{"role": "user", "content": "こんにちは"}],
)
print(message.content[0].text)
