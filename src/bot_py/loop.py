from .config import MODEL

# run_turn(): the agent loop
def run_turn(client: any, user_text: str):
  response = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    output_config={"effort": "low"},   # Opus 5.5 always thinks; this keeps it quick and cheap
    messages=[{"role": "user", "content": user_text}],
  )

  for block in response.content:
    if block.type == "text":
      print(block.text)