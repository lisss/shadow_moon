# 📧 Email Setup Guide

## ✅ Email is FREE and Ready!

No costs, no registration needed, works immediately!

## Quick Setup (5 minutes)

### Step 1: Set Up Gmail App Password

**For Gmail (recommended):**

1. Go to: https://myaccount.google.com/apppasswords
2. Create an App Password for "Mail"
3. Copy the 16-character password

**For Other Email:**
- Use your email provider's SMTP settings

### Step 2: Add to Environment Variables

```bash
# Open bash profile:
nano ~/.bash_profile

# Add these lines:
export SENDER_EMAIL='your.email@gmail.com'
export SENDER_PASSWORD='your-app-password-here'
export RECIPIENT_EMAIL='friend@example.com'

# Optional (defaults to Gmail):
export SMTP_SERVER='smtp.gmail.com'
export SMTP_PORT='587'

# Save and reload:
source ~/.bash_profile
```

### Step 3: Send the Surprise!

```bash
# Use default recipient (RECIPIENT_EMAIL):
./send-email

# Or send to anyone:
./send-email friend@example.com

# Via Makefile:
make send-email
```

## How It Works

**The email includes:**
- 🌙 Beautiful moon phase visualization (image)
- 📅 Current moon data (date, phase, illumination)
- 🌕 Next full moon date
- 🌑 Next new moon date
- ❤️ Your personal message

**Example email will look like:**

```
Subject: 🌙 Today's Moon Phase

[Beautiful moon image]

Moon Phase: Waning Crescent 🌘
Date: 15-01-2026
Illumination: 8.0%
Moon Age: 0.4 days

Next Full Moon: 01-02-2026
Next New Moon: 18-01-2026

Добраночку, любове, кохаю тебе 3000!!! 🖤
```

## Gmail Setup (Detailed)

### 1. Enable 2-Step Verification

1. Go to: https://myaccount.google.com/security
2. Enable "2-Step Verification"
3. Follow the setup wizard

### 2. Create App Password

1. Go to: https://myaccount.google.com/apppasswords
2. Select "Mail" and your device
3. Click "Generate"
4. Copy the 16-character password (e.g., `abcd efgh ijkl mnop`)
5. Use this password (not your regular Gmail password!)

### 3. Test

```bash
# Add to bash profile:
export SENDER_EMAIL='youremail@gmail.com'
export SENDER_PASSWORD='abcd efgh ijkl mnop'  # App password
export RECIPIENT_EMAIL='friend@example.com'

# Reload:
source ~/.bash_profile

# Send:
./send-email
```

## Other Email Providers

### Outlook/Hotmail
```bash
export SMTP_SERVER='smtp-mail.outlook.com'
export SMTP_PORT='587'
export SENDER_EMAIL='your@outlook.com'
export SENDER_PASSWORD='your-password'
```

### Yahoo
```bash
export SMTP_SERVER='smtp.mail.yahoo.com'
export SMTP_PORT='587'
export SENDER_EMAIL='your@yahoo.com'
export SENDER_PASSWORD='your-app-password'
```

### Custom SMTP
```bash
export SMTP_SERVER='mail.yourdomain.com'
export SMTP_PORT='587'
export SENDER_EMAIL='you@yourdomain.com'
export SENDER_PASSWORD='your-password'
```

## Troubleshooting

### "Authentication failed"
- Make sure you're using an **App Password**, not your regular password
- Enable 2-Step Verification first
- Check the password has no spaces

### "Connection refused"
- Check SMTP_SERVER and SMTP_PORT are correct
- Try port 465 (SSL) or 587 (TLS)
- Check firewall isn't blocking

### "Recipient email not specified"
- Set RECIPIENT_EMAIL in bash profile
- Or provide email as argument: `./send-email friend@example.com`

## Quick Commands

```bash
# Check current settings:
echo "Sender: $SENDER_EMAIL"
echo "Recipient: $RECIPIENT_EMAIL"

# Test sending:
./send-email yourfriend@gmail.com

# Send to default:
./send-email

# Via make:
make send-email
```

## Cost Comparison

| Method | Setup Time | Cost | Registration |
|--------|-----------|------|--------------|
| **Email** | ✅ 5 min | ✅ FREE | ❌ No |
| SMS | 10 min | ❌ $1/month | ❌ No |
| WhatsApp | 30 sec | ✅ FREE | ✅ Yes |

**Email is the winner for surprise messages!** 📧✨

## After Setup

Once configured, you can:

```bash
# Send to your friend:
./send-email friend@example.com

# Schedule daily emails (cron):
# Add to crontab: 0 20 * * * cd /path/to/shadow_moon && ./send-email

# Send to multiple people:
./send-email person1@example.com
./send-email person2@example.com
```

Perfect for surprise moon phase messages! 🌙💕
