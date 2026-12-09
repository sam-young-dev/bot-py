from .loop import run_turn
import anthropic

# main(): the chat prompt where you type
def main() -> None:
    client = anthropic.Anthropic()
    history = []

    while True:
        try:
            user_text = input("> ")
        except (EOFError, KeyboardInterrupt):
            break
        match user_text.strip():
            case "/exit":
                break
            case "/reset":
                history.clear()
            case _:
                run_turn(client, history, user_text)

                
