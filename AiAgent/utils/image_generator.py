import requests
import os
import urllib.parse

def generate_image(prompt, filename):
    print(f"🖼️ Generating image: {filename}")

    try:
        encoded_prompt = urllib.parse.quote(prompt)

        # 🔥 USE MIRROR DOMAIN (works in India)
        url = f"https://image.pollinations.xyz/prompt/{encoded_prompt}?width=1024&height=1024&model=flux"

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "image/png,image/jpeg"
        }

        response = requests.get(url, headers=headers, timeout=120)

        if response.status_code != 200:
            print("❌ Image generation failed:", response.status_code)
            return

        os.makedirs("outputs/images", exist_ok=True)
        path = f"outputs/images/{filename}.png"

        with open(path, "wb") as f:
            f.write(response.content)

        print(f"✅ Saved → {path}")

    except Exception as e:
        print("❌ Image generation error:", e)
