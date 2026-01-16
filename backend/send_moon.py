#!/usr/bin/env python3
"""
Script to send daily moon phase images via email.
Can be scheduled with cron or used manually.
"""

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from datetime import datetime
from dotenv import load_dotenv
import io

from app import get_moon_phase, generate_moon_image

# Load environment variables
load_dotenv()


def create_moon_email(recipient_email, moon_data, moon_image):
    """
    Create a beautiful HTML email with moon phase information and image.
    """
    msg = MIMEMultipart("related")
    msg["Subject"] = f"🌙 Today's Moon: {moon_data['phase_name']} {moon_data['emoji']}"
    msg["From"] = os.getenv("SENDER_EMAIL", "moon@Shadow Moon.app")
    msg["To"] = recipient_email

    # Create HTML body
    html = f"""
    <html>
      <head>
        <style>
          body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(to bottom, #0a0a1a 0%, #1a1a3a 100%);
            color: #ffffff;
            padding: 20px;
            margin: 0;
          }}
          .container {{
            max-width: 600px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
          }}
          .header {{
            text-align: center;
            margin-bottom: 30px;
          }}
          .header h1 {{
            font-size: 2.5rem;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #ffffff 0%, #a8c0ff 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
          }}
          .moon-image {{
            text-align: center;
            margin: 30px 0;
          }}
          .moon-image img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
          }}
          .moon-info {{
            background: rgba(255, 255, 255, 0.08);
            border-radius: 15px;
            padding: 20px;
            margin: 20px 0;
          }}
          .info-row {{
            display: flex;
            justify-content: space-between;
            padding: 10px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
          }}
          .info-row:last-child {{
            border-bottom: none;
          }}
          .info-label {{
            color: #b8c6db;
            font-weight: 500;
          }}
          .info-value {{
            color: #ffffff;
            font-weight: 600;
          }}
          .footer {{
            text-align: center;
            margin-top: 30px;
            color: #8b98a8;
            font-size: 0.9rem;
          }}
          .love-note {{
            text-align: center;
            font-style: italic;
            color: #ffd1dc;
            margin: 20px 0;
            font-size: 1.1rem;
          }}
        </style>
      </head>
      <body>
        <div class="container">
          <div class="header">
            <h1>🌙 Shadow Moon</h1>
            <p style="color: #b8c6db;">Your Daily Moon Phase</p>
          </div>
          
          <div class="moon-image">
            <img src="cid:moon_image" alt="Today's Moon Phase" />
          </div>
          
          <div class="love-note">
            <p>✨ Thinking of you under the same moon ✨</p>
          </div>
          
          <div class="moon-info">
            <h2 style="text-align: center; margin-bottom: 20px;">
              {moon_data['phase_name']} {moon_data['emoji']}
            </h2>
            <p style="text-align: center; color: #b8c6db; margin-bottom: 20px;">
              {datetime.strptime(moon_data['date'], '%d-%m-%Y').strftime('%A, %B %d, %Y')}
            </p>
            
            <div class="info-row">
              <span class="info-label">Illumination</span>
              <span class="info-value">{moon_data['illumination']:.1f}%</span>
            </div>
            <div class="info-row">
              <span class="info-label">Moon Age</span>
              <span class="info-value">{moon_data['age_days']} days</span>
            </div>
            <div class="info-row">
              <span class="info-label">Phase Angle</span>
              <span class="info-value">{moon_data['phase_angle']:.1f}°</span>
            </div>
          </div>
          
          <div class="moon-info">
            <div class="info-row">
              <span class="info-label">🌕 Next Full Moon</span>
              <span class="info-value">{datetime.strptime(moon_data['next_full_moon'].split()[0], '%Y/%m/%d').strftime('%d-%m-%Y')}</span>
            </div>
            <div class="info-row">
              <span class="info-label">🌑 Next New Moon</span>
              <span class="info-value">{datetime.strptime(moon_data['next_new_moon'].split()[0], '%Y/%m/%d').strftime('%d-%m-%Y')}</span>
            </div>
          </div>
          
          <div class="footer">
            <p>Sent with love by Shadow Moon 💕</p>
            <p style="font-size: 0.8rem; margin-top: 10px;">
              No matter where we are, we're always under the same moon
            </p>
          </div>
        </div>
      </body>
    </html>
    """

    # Attach HTML content
    msg_html = MIMEText(html, "html")
    msg.attach(msg_html)

    # Attach moon image
    img_io = io.BytesIO()
    moon_image.save(img_io, "PNG")
    img_io.seek(0)

    msg_image = MIMEImage(img_io.read())
    msg_image.add_header("Content-ID", "<moon_image>")
    msg.attach(msg_image)

    return msg


def send_email(recipient_email, msg):
    """
    Send email using SMTP.
    Supports Gmail, Outlook, and custom SMTP servers.
    """
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")

    if not sender_email or not sender_password:
        raise ValueError(
            "SENDER_EMAIL and SENDER_PASSWORD must be set in environment variables (bash profile)"
        )

    try:
        # Create SMTP session
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)

        # Send email
        server.send_message(msg)
        server.quit()

        print(f"✅ Moon phase email sent successfully to {recipient_email}")
        return True
    except Exception as e:
        print(f"❌ Failed to send email: {str(e)}")
        return False


def send_daily_moon(recipient_email):
    """
    Main function to generate and send daily moon phase email.
    """
    try:
        print("🌙 Generating moon phase data...")
        moon_data = get_moon_phase()

        print("🎨 Creating moon visualization...")
        moon_image = generate_moon_image(moon_data)

        print("📧 Preparing email...")
        msg = create_moon_email(recipient_email, moon_data, moon_image)

        print("📬 Sending email...")
        return send_email(recipient_email, msg)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


if __name__ == "__main__":
    import sys

    # Get recipient email from command line or environment variable
    recipient = os.getenv("RECIPIENT_EMAIL")

    if len(sys.argv) > 1:
        recipient = sys.argv[1]

    if not recipient:
        print("❌ Error: No recipient email specified")
        print("Usage: python send_moon.py recipient@example.com")
        print("Or set RECIPIENT_EMAIL in bash profile (export RECIPIENT_EMAIL='email@example.com')")
        sys.exit(1)

    print(f"📧 Sending daily moon update to {recipient}")
    success = send_daily_moon(recipient)

    sys.exit(0 if success else 1)
