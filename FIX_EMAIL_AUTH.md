# 🔐 Fix Gmail Authentication Error

## The Problem

```
❌ Application-specific password required
```

You're using your **regular Gmail password**. Gmail needs a special **App Password** for third-party apps.

## The Fix (2 minutes)

### Step 1: Enable 2-Step Verification (if not already)

1. Go to: https://myaccount.google.com/security
2. Click "2-Step Verification"
3. Follow the setup wizard
4. **This is required** for App Passwords

### Step 2: Create App Password

I just opened this page: https://myaccount.google.com/apppasswords

**On that page:**
1. Click "Select app" → Choose "Mail"
2. Click "Select device" → Choose "Other (Custom name)"
3. Type: "Shadow Moon"
4. Click "Generate"
5. **Copy the 16-character password** (like: `abcd efgh ijkl mnop`)
6. **Important:** Remove the spaces! Use: `abcdefghijklmnop`

### Step 3: Update Your Bash Profile

```bash
# Open bash profile:
nano ~/.bash_profile

# Find the line with SENDER_PASSWORD and update it:
export SENDER_PASSWORD='abcdefghijklmnop'  # Your NEW app password (no spaces!)

# Save (Ctrl+O, Enter, Ctrl+X)
# Reload:
source ~/.bash_profile
```

### Step 4: Test Again

```bash
./send-email yourfriend@example.com
```

## Common Mistakes

### ❌ Using regular password
```bash
export SENDER_PASSWORD='MyGmailPassword123'  # WRONG!
```

### ✅ Using App Password
```bash
export SENDER_PASSWORD='abcdefghijklmnop'  # CORRECT!
```

### ❌ Including spaces from Gmail
```bash
export SENDER_PASSWORD='abcd efgh ijkl mnop'  # WRONG! (has spaces)
```

### ✅ Removing spaces
```bash
export SENDER_PASSWORD='abcdefghijklmnop'  # CORRECT!
```

## Quick Commands

```bash
# Check what password you're using (first few chars):
echo $SENDER_PASSWORD | cut -c1-4

# Update it:
nano ~/.bash_profile
# Change SENDER_PASSWORD line
source ~/.bash_profile

# Test:
./send-email yourfriend@example.com
```

## If You Can't Access App Passwords

**Reason 1: 2-Step Verification not enabled**
- Go to: https://myaccount.google.com/security
- Enable "2-Step Verification" first
- Then create App Password

**Reason 2: Work/School account**
- Your admin might have disabled App Passwords
- Ask your IT department
- Or use a personal Gmail account

**Reason 3: Recently changed password**
- Wait 24 hours
- Old App Passwords become invalid when you change your main password
- Create a new App Password

## Alternative: Use Different Email

If Gmail is too complicated, use another email service:

### Outlook/Hotmail (easier)
```bash
export SMTP_SERVER='smtp-mail.outlook.com'
export SMTP_PORT='587'
export SENDER_EMAIL='your@outlook.com'
export SENDER_PASSWORD='your-regular-password'  # Regular password works!
```

### Yahoo
```bash
export SMTP_SERVER='smtp.mail.yahoo.com'
export SMTP_PORT='587'
export SENDER_EMAIL='your@yahoo.com'
export SENDER_PASSWORD='your-app-password'  # Also needs app password
```

## Full Setup Example

```bash
# 1. Open bash profile
nano ~/.bash_profile

# 2. Add these lines (update with YOUR details):
export SENDER_EMAIL='yourname@gmail.com'
export SENDER_PASSWORD='abcdefghijklmnop'  # 16-char app password, no spaces
export RECIPIENT_EMAIL='friend@example.com'
export SMTP_SERVER='smtp.gmail.com'
export SMTP_PORT='587'

# 3. Save and reload
source ~/.bash_profile

# 4. Test
./send-email
```

## Success Looks Like

```bash
$ ./send-email friend@example.com

📧 Sending moon phase email to: friend@example.com

🌙 Generating moon phase data...
🎨 Creating moon visualization...
📧 Preparing email...
📬 Sending email...
✅ Moon phase email sent successfully to friend@example.com

✅ Done!
```

## Still Having Issues?

### Test your credentials:
```bash
cd backend
source ../venv/bin/activate
python -c "
import smtplib
import os
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(os.getenv('SENDER_EMAIL'), os.getenv('SENDER_PASSWORD'))
print('✅ Login successful!')
server.quit()
"
```

If this fails, your App Password is wrong or not set correctly.

## Summary

1. ✅ Enable 2-Step Verification
2. ✅ Create App Password at: https://myaccount.google.com/apppasswords
3. ✅ Copy password (remove spaces!)
4. ✅ Update `SENDER_PASSWORD` in ~/.bash_profile
5. ✅ Run `source ~/.bash_profile`
6. ✅ Test with `./send-email`

**You MUST use an App Password, not your regular Gmail password!** 🔐
