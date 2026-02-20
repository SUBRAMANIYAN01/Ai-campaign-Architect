import os
import webbrowser
import subprocess

def open_file(path):
    if os.name == "nt":
        os.startfile(path)
    else:
        subprocess.call(["open", path])

def prepare_video_assets():
    print("\n🎬 Preparing assets for AI video creation...")

    base_dir = os.getcwd()

    script_path = os.path.join(base_dir, "outputs", "video_script.txt")
    images_path = os.path.join(base_dir, "outputs", "images")

    # Open script if exists
    # if os.path.exists(script_path):
    #     print("📄 Opening video script...")
    #     open_file(script_path)
    # else:
    #     print("⚠️ video_script.txt not found. Run pipeline first.")

    # Open images folder if exists
    # if os.path.exists(images_path):
    #     print("🖼️ Opening images folder...")
    #     open_file(images_path)
    # else:
    #     print("⚠️ images folder not found.")

    # Always open video tool
    #print("🌐 Opening CapCut Script-to-Video...")
    #webbrowser.open("https://www.capcut.com/tools/script-to-video")

    print("✅ Ready to generate video!")
