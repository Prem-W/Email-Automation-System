import argparse
import logging
import os
from pathlib import Path

from ema_system.messages import build_message
from ema_system.recipients import load_recipients
from ema_system.sender import send_all


def main():
    p = argparse.ArgumentParser(description="Ema-System: personalized email automation")
    p.add_argument("--recipients", default="recipients.csv")
    p.add_argument("--template", default="templates/welcome.txt")
    p.add_argument("--send", action="store_true", help="send for real (default: preview)")
    args = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    user = os.getenv("EMA_USER", "you@example.com")
    template = Path(args.template).read_text(encoding="utf-8")
    messages = [build_message(template, r, user) for r in load_recipients(args.recipients)]

    if not args.send:
        for m in messages:
            print(f"To: {m['To']}\nSubject: {m['Subject']}\n\n{m.get_content()}{'-' * 40}")
        print(f"Preview only: {len(messages)} message(s). Add --send to send.")
        return

    password = os.getenv("EMA_PASSWORD")
    if not password or "EMA_USER" not in os.environ:
        raise SystemExit("Set EMA_USER and EMA_PASSWORD first (see README).")
    print(f"Sent {send_all(messages, user, password)} of {len(messages)}.")


if __name__ == "__main__":
    main()
