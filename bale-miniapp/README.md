# Bale bot with a Mini App

    bot.py             the bot
    requirements.txt   Python dependency
    webapp/            upload this whole folder to your HTTPS host
      index.html       the Mini App
      image.jpg        your image
      Vazirmatn.woff2  Persian font (license: OFL.txt)

## 1. Get a token
In Bale, open @botfather, create a bot and copy its token.
Keep the token private and do not put it in the code.

## 2. Host the Mini App
Upload the contents of `webapp/` to one folder on a domain with a valid SSL
certificate (cPanel `public_html/webapp/`, Nginx, etc.).
Open `https://YOUR-DOMAIN/webapp/index.html` in a phone browser and check that
the image, text and font appear.

## 3. Run the bot (Python 3.10+)

Linux / macOS:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    export BALE_TOKEN="your-token"
    export WEBAPP_URL="https://YOUR-DOMAIN/webapp/index.html"
    python bot.py

Windows PowerShell:

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    $env:BALE_TOKEN="your-token"
    $env:WEBAPP_URL="https://YOUR-DOMAIN/webapp/index.html"
    python bot.py

Send `/start` to the bot and tap the button.

## Keep it running (Linux, systemd)
Create `/etc/bale-bot.env` (then `chmod 600` it):

    BALE_TOKEN=your-token
    WEBAPP_URL=https://YOUR-DOMAIN/webapp/index.html

Create `/etc/systemd/system/bale-bot.service`, adjusting the paths:

    [Unit]
    Description=Bale bot
    After=network-online.target

    [Service]
    WorkingDirectory=/opt/bale-miniapp
    EnvironmentFile=/etc/bale-bot.env
    ExecStart=/opt/bale-miniapp/.venv/bin/python bot.py
    Restart=always

    [Install]
    WantedBy=multi-user.target

Then: `sudo systemctl enable --now bale-bot`

## Troubleshooting
| Problem | Check |
|---|---|
| `InvalidToken` at startup | Token copied completely, no extra spaces |
| `Conflict` error | Only one copy of the bot may poll at a time |
| Blank Mini App | URL opens in a browser; certificate is valid |
| Old page or image still shows | Add `?v=2` to `WEBAPP_URL` or rename the image |
| Phone number not dialing | Some in-app web views block `tel:`; the number can still be copied |
