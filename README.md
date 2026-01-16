# 🌙 Shadow Moon

Send your partner beautiful moon phase updates every day. Because no matter where you are, you're always under the same moon.

**TL;DR:** `./start.sh` then open http://localhost:3000

See all commands: `make help`

## What This Does

- Shows the current moon phase with a beautiful visualization
- Sends daily moon updates to your partner via email
- Runs automatically every day at whatever time you choose

## Get Started

### Option 1: Without Docker

```bash
./start.sh
```

### Option 2: With Docker

```bash
./run-docker
```

Open **http://localhost:3000** and you'll see today's moon phase.

## Send Your First Moon Update

### Setup Email Credentials

All credentials go in your bash profile (not in the code!):

```bash
# Edit your profile
nano ~/.bash_profile  # or ~/.zshrc if you use zsh

# Add email settings:
export SENDER_EMAIL="youremail@gmail.com"
export SENDER_PASSWORD="your-app-password"
export RECIPIENT_EMAIL="partner@gmail.com"
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"

# Save and reload
source ~/.bash_profile
```

### Get Gmail App Password

1. Go to: https://myaccount.google.com/apppasswords
2. Generate an App Password for "Mail"
3. Copy the password (remove spaces!)
4. Use that as your `SENDER_PASSWORD`

### Send Email

```bash
# Send to recipient from RECIPIENT_EMAIL:
./send-email

# Or send to anyone:
./send-email friend@example.com

# Via make:
make send-email
```

## Available Commands

```bash
make help          # Show all commands
make run           # Start the app
make stop          # Stop all services
make send-email    # Send moon phase email
make docker-up     # Start with Docker
make docker-down   # Stop Docker containers
make install       # Install dependencies
make clean         # Clean up temp files
```

## Schedule Daily Updates

Want it to send automatically every day? Set up a cron job:

```bash
cd backend
./setup_cron.sh
```

This will ask you what time you want to send the daily update.

## Project Structure

```
shadow_moon/
├── backend/          # Flask API
│   ├── app.py       # Moon phase API
│   └── send_moon.py # Email sender
├── frontend/         # React UI
│   └── src/
│       └── App.tsx  # Main app
├── start.sh         # Start everything
├── stop.sh          # Stop everything
└── send-email       # Send email script
```

## How It Works

**Backend:**
- Calculates current moon phase using `ephem` library
- Generates beautiful moon visualization image
- Provides REST API at http://localhost:5555/api/moon

**Frontend:**
- React app showing moon phase data
- Real-time updates from backend API
- Beautiful starry background

**Email:**
- HTML email with moon image and data
- Includes next full/new moon dates
- Personal message at the bottom

## Tech Stack

- **Backend:** Python, Flask, ephem, Pillow
- **Frontend:** React, TypeScript
- **Email:** SMTP (Gmail/Outlook/etc)
- **Deployment:** Docker or local

## Customization

### Change the Message

Edit `backend/send_moon.py` around line 160 to change the message.

### Change Moon Image Style

Edit `backend/app.py` in the `generate_moon_image()` function to customize colors, stars, etc.

### Change Send Time

```bash
cd backend
./setup_cron.sh
# Follow prompts to set your preferred time
```

## Troubleshooting

### Email Not Sending

**Error: "Application-specific password required"**
- You need a Gmail App Password, not your regular password
- Go to: https://myaccount.google.com/apppasswords
- See `FIX_EMAIL_AUTH.md` for detailed instructions

**Error: "Authentication failed"**
- Double-check SENDER_EMAIL and SENDER_PASSWORD
- Make sure you've enabled 2-Step Verification in Gmail
- Remove spaces from the app password

### App Not Starting

**Port already in use:**
```bash
./stop.sh
# Wait a few seconds
./start.sh
```

**Virtual environment issues:**
```bash
make setup-venv
make install
./start.sh
```

### Frontend Shows No Data

- Make sure backend is running: `curl http://localhost:5555/api/moon`
- Check backend logs: `tail -f backend.log`

## Environment Variables Reference

```bash
# Required for email:
export SENDER_EMAIL="youremail@gmail.com"
export SENDER_PASSWORD="your-app-password"
export RECIPIENT_EMAIL="partner@gmail.com"

# Optional (have defaults):
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
```

## FAQ

**Q: Is this free?**
A: Yes! Everything is free. Just needs a Gmail account.

**Q: Can I send to multiple people?**
A: Yes! Just run `./send-email` multiple times with different addresses.

**Q: How do I stop daily emails?**
A: Run `crontab -e` and remove the shadow_moon line, or comment it out with #

**Q: Can I use a different email provider?**
A: Yes! Just change SMTP_SERVER and SMTP_PORT. Examples in `EMAIL_SETUP.md`

**Q: Does my computer need to be on?**
A: For scheduled sends, yes. Or deploy to a server (see Docker option).

**Q: How accurate is the moon data?**
A: Very accurate! Uses the `ephem` library which calculates astronomical data precisely.

## Contributing

Feel free to customize this for your own use! The code is simple and well-commented.

## License

Made with 💕 for sharing moon phases with someone special.

---

**Remember:** No matter where you are, you're always under the same moon. 🌙
