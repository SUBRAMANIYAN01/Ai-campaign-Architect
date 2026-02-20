import os
from moviepy.editor import ImageClip, concatenate_videoclips

def create_video_from_images():
    image_folder = "outputs/images"

    # If image folder doesn't exist → skip video generation
    if not os.path.exists(image_folder):
        print("⚠️ No images folder found. Skipping video generation.")
        return

    images = [
        f"{image_folder}/{img}"
        for img in os.listdir(image_folder)
        if img.endswith(".png") and os.path.getsize(f"{image_folder}/{img}") > 0
    ]

    # If no valid images → skip video
    if not images:
        print("⚠️ No valid images found. Skipping video generation.")
        return

    print("🎬 Creating video from images...")

    clips = []
    for img in images:
        clip = ImageClip(img).set_duration(3)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    video.write_videofile("outputs/campaign_video.mp4", fps=24)

    print("✅ Video saved → outputs/campaign_video.mp4")
