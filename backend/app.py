from flask import Flask, jsonify, send_file
from flask_cors import CORS
import ephem
from datetime import datetime
import math
from PIL import Image, ImageDraw
import io
import os

app = Flask(__name__)
CORS(app)


def get_moon_phase():
    now = datetime.utcnow()
    moon = ephem.Moon(now)

    # Moon illumination (0 to 1)
    illumination = moon.phase / 100.0

    # Calculate phase angle (0 to 360 degrees)
    # 0/360 = New Moon, 90 = First Quarter, 180 = Full Moon, 270 = Last Quarter
    observer = ephem.Observer()
    observer.date = now

    moon.compute(observer)
    sun = ephem.Sun(observer)
    sun.compute(observer)

    # Phase angle calculation
    moon_lon = math.degrees(moon.ra)
    sun_lon = math.degrees(sun.ra)
    phase_angle = (moon_lon - sun_lon) % 360

    # Determine moon phase name
    if illumination < 0.02:
        phase_name = "New Moon"
        emoji = "🌑"
    elif illumination < 0.48:
        if phase_angle < 180:
            phase_name = "Waxing Crescent"
            emoji = "🌒"
        else:
            phase_name = "Waning Crescent"
            emoji = "🌘"
    elif illumination < 0.52:
        if phase_angle < 180:
            phase_name = "First Quarter"
            emoji = "🌓"
        else:
            phase_name = "Last Quarter"
            emoji = "🌗"
    elif illumination < 0.98:
        if phase_angle < 180:
            phase_name = "Waxing Gibbous"
            emoji = "🌔"
        else:
            phase_name = "Waning Gibbous"
            emoji = "🌖"
    else:
        phase_name = "Full Moon"
        emoji = "🌕"

    # Calculate next full moon
    next_full = ephem.next_full_moon(now)
    next_new = ephem.next_new_moon(now)

    return {
        "date": now.strftime("%d-%m-%Y"),
        "time": now.strftime("%H:%M:%S UTC"),
        "phase_name": phase_name,
        "emoji": emoji,
        "illumination": round(illumination * 100, 2),
        "phase_angle": round(phase_angle, 2),
        "next_full_moon": str(next_full),
        "next_new_moon": str(next_new),
        "age_days": round(moon.moon_phase / (2 * math.pi) * 29.53, 1),
    }


def generate_moon_image(moon_data):
    """
    Generate a beautiful moon image based on the moon phase data.
    """
    # Image dimensions
    width, height = 800, 800

    # Create image with dark sky background
    img = Image.new("RGB", (width, height), color="#0a0a1a")
    draw = ImageDraw.Draw(img)

    # Add stars
    import random

    random.seed(42)  # Consistent stars each time
    for _ in range(150):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(1, 3)
        brightness = random.randint(180, 255)
        color = (brightness, brightness, brightness)
        draw.ellipse([x, y, x + size, y + size], fill=color)

    # Moon parameters
    moon_center_x = width // 2
    moon_center_y = height // 2
    moon_radius = 150

    # Draw moon (base)
    moon_color = "#f4f4f4"
    draw.ellipse(
        [
            moon_center_x - moon_radius,
            moon_center_y - moon_radius,
            moon_center_x + moon_radius,
            moon_center_y + moon_radius,
        ],
        fill=moon_color,
    )

    # Add some subtle crater texture
    crater_color = "#e0e0e0"
    random.seed(123)  # Consistent craters
    for _ in range(20):
        crater_x = moon_center_x + random.randint(-moon_radius + 20, moon_radius - 20)
        crater_y = moon_center_y + random.randint(-moon_radius + 20, moon_radius - 20)
        crater_size = random.randint(5, 20)
        draw.ellipse(
            [
                crater_x - crater_size,
                crater_y - crater_size,
                crater_x + crater_size,
                crater_y + crater_size,
            ],
            fill=crater_color,
        )

    # Draw shadow for moon phase
    illumination = moon_data["illumination"] / 100.0
    phase_angle = moon_data["phase_angle"]

    # Create a shadow overlay
    shadow_img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow_img)

    if illumination < 0.99:  # Not full moon
        if phase_angle < 180:  # Waxing (shadow on left)
            # Calculate shadow width
            shadow_offset = int(moon_radius * 2 * (1 - illumination))
            shadow_draw.ellipse(
                [
                    moon_center_x - moon_radius - shadow_offset,
                    moon_center_y - moon_radius,
                    moon_center_x + moon_radius - shadow_offset,
                    moon_center_y + moon_radius,
                ],
                fill=(10, 10, 26, 220),
            )
        else:  # Waning (shadow on right)
            shadow_offset = int(moon_radius * 2 * (1 - illumination))
            shadow_draw.ellipse(
                [
                    moon_center_x - moon_radius + shadow_offset,
                    moon_center_y - moon_radius,
                    moon_center_x + moon_radius + shadow_offset,
                    moon_center_y + moon_radius,
                ],
                fill=(10, 10, 26, 220),
            )

    # Composite the shadow
    img.paste(shadow_img, (0, 0), shadow_img)

    return img


@app.route("/")
def home():
    return jsonify(
        {
            "message": "Moon Phase API",
            "endpoints": {
                "/api/moon": "Get current moon phase data",
                "/api/moon/image": "Get moon phase visualization image",
            },
        }
    )


@app.route("/api/moon", methods=["GET"])
def moon_phase():
    """Return current moon phase information as JSON."""
    try:
        moon_data = get_moon_phase()
        return jsonify(moon_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/moon/image", methods=["GET"])
def moon_image():
    """Return a generated moon phase image."""
    try:
        moon_data = get_moon_phase()
        img = generate_moon_image(moon_data)

        # Save to BytesIO
        img_io = io.BytesIO()
        img.save(img_io, "PNG")
        img_io.seek(0)

        return send_file(img_io, mimetype="image/png")
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5555))
    app.run(debug=True, host="0.0.0.0", port=port)
