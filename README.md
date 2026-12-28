# Ema-System

Sends personalized emails from your own Gmail account to a CSV list. Python 3.9+, no third-party packages needed to run.

## Use
1. Edit `recipients.csv` and `templates/welcome.txt` (`$column` inserts a CSV value).
2. Preview: `python main.py`
3. Turn on Google 2-Step Verification and create an app password.
4. Set `EMA_USER` (your address) and `EMA_PASSWORD` (the app password) as environment variables.
5. Send: `python main.py --send`

Each run sends at most 50 messages, 5 seconds apart. Only email people who expect to hear from you.

## Test
`pip install -r requirements.txt` then `python -m pytest`
