from utils.image_generator import generate_image

def generate_campaign_images(brief):
    print("\n🖼️ Generating campaign images...")

    prompts = [
        f"ultra realistic product photography, studio lighting, 4k, {brief}",
        f"instagram advertisement banner, modern marketing design, {brief}",
        f"cinematic website hero image, dramatic lighting, {brief}",
    ]

    for i, prompt in enumerate(prompts):
        generate_image(prompt, f"campaign_image_{i+1}")
