from .config import MODEL, MAX_STEPS
from .tools import TOOLS, RUNNERS

# run_turn(): the agent loop
def run_turn(client, history: list, user_text: str):
  start = len(history)
  history.append({ "role": "user", "content": user_text})

  for step in range(MAX_STEPS):
    response = client.messages.create(
      model=MODEL,
      tools=TOOLS,
      max_tokens=16000,
      output_config={"effort": "low"},
      messages=history,
    )

    if response.stop_reason == "refusal":
      del history[start:]
      print("Refusal")
      return

    history.append({ "role": "assistant", "content": response.content })

    for block in response.content:
      if block.type == "text":
        print(block.text)

    tool_calls = [b for b in response.content if b.type == "tool_use"]

    if not tool_calls:
      return
  
    results = []
    for call in tool_calls:
      try:
        output = RUNNERS[call.name](call.input)
        results.append({"type": "tool_result", "tool_use_id": call.id, "content": output})
      except Exception as e:
        results.append({
          "type": "tool_result",
          "tool_use_id": call.id,
          "content": f"{type(e).__name__}: {e}",
          "is_error": True,
        })
    history.append({"role": "user", "content": results})

  print(f"(stopped after {MAX_STEPS} steps)")