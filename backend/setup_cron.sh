#!/bin/bash

echo "🌙 Shadow Moon - Cron Job Setup"
echo "================================"
echo ""
echo "This will schedule daily moon phase emails to be sent automatically."
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

echo "📧 What time do you want to send the daily email?"
echo "Enter hour (0-23):"
read hour

echo "Enter minute (0-59):"
read minute

if ! [[ "$hour" =~ ^[0-9]+$ ]] || [ "$hour" -lt 0 ] || [ "$hour" -gt 23 ]; then
    echo "❌ Invalid hour. Must be between 0-23."
    exit 1
fi

if ! [[ "$minute" =~ ^[0-9]+$ ]] || [ "$minute" -lt 0 ] || [ "$minute" -gt 59 ]; then
    echo "❌ Invalid minute. Must be between 0-59."
    exit 1
fi

CRON_COMMAND="$minute $hour * * * cd $PROJECT_ROOT && ./send-email >> $PROJECT_ROOT/cron.log 2>&1"

echo ""
echo "📋 This cron job will be added:"
echo "$CRON_COMMAND"
echo ""
echo "Is this correct? (y/n)"
read confirm

if [ "$confirm" != "y" ]; then
    echo "❌ Aborted."
    exit 0
fi

(crontab -l 2>/dev/null | grep -v "shadow_moon\|send-email"; echo "# Shadow Moon - Daily email at $hour:$minute") | crontab -
(crontab -l 2>/dev/null; echo "$CRON_COMMAND") | crontab -

echo ""
echo "✅ Cron job added successfully!"
echo ""
echo "📧 Daily email will be sent at $hour:$(printf '%02d' $minute)"
echo ""
echo "To view your cron jobs:"
echo "  crontab -l"
echo ""
echo "To remove this cron job:"
echo "  crontab -e"
echo "  (then delete the shadow_moon line)"
echo ""
