from .config import MODEL

# run_turn(): the agent loop
def run_turn(client, history: list, user_text: str):
  history.append({ "role": "user", "content": user_text})

  response = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    output_config={"effort": "low"},
    messages=history,
  )

  history.append({ "role": "assistant", "content": response.content })

  for block in response.content:
    if block.type == "text":
      print(block.text)