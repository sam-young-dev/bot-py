from .loop import run_turn
import anthropic

# main(): the chat prompt where you type
def main() -> None:
    while True:
        try:
            user_text = input("> ")
        except (EOFError, KeyboardInterrupt):
            break
        match user_text.strip():
            case "/exit":
                break
            case "/reset":
                break
            case _:
                client = anthropic.Anthropic()
                run_turn(client, user_text)

                
