from utils.llm import ask_landing_llm
import os

LANDING_PAGE_PROMPT = """
You are an expert conversion copywriter and senior front-end web designer.

Create a fully responsive, modern, single-page HTML landing page for the following campaign.

CAMPAIGN BRIEF:
{brief}

STRICT RULES:
- Return ONLY raw HTML. No markdown, no triple backticks, no explanation.
- All CSS must be inside a <style> tag in the <head>. No external CSS files.
- Use a clean, modern design with a consistent color palette derived from the brand tone in the brief.
- Every section must use REAL copy pulled directly from the brief (product name, benefits, audience, USP).
- Do NOT use placeholder text like "Lorem ipsum" or generic filler like "Our Product" or "Feature 1".
- For images, use https://source.unsplash.com/1200x600/?<relevant_keyword> URLs based on the product.

SECTIONS TO INCLUDE (in this order):

1. HERO
   - Bold headline using the Key Message from the brief
   - Subheadline describing the Core Problem it solves
   - A primary CTA button (e.g. "Get Started", "Try Free", etc. — match brand tone)
   - Hero background image from Unsplash relevant to the product

2. FEATURES
   - 3 feature cards with icons (use Unicode/emoji icons or inline SVG)
   - Each feature title and description must come from the brief's Main Benefits

3. BENEFITS
   - A two-column section: left side bold value statement, right side 4-5 bullet points from the brief

4. HOW IT WORKS
   - 3-step process section explaining how to get started with the product

5. TESTIMONIALS
   - 3 realistic fake testimonials written in the voice of the Target Audience
   - Include name, role, and a star rating (★★★★★)

6. PRICING (only if relevant to brief, otherwise skip)
   - 3 pricing tiers: Free/Starter, Pro, Enterprise
   - Highlight the middle tier as "Most Popular"

7. FAQ
   - 4 relevant frequently asked questions with answers based on the brief

8. CTA SECTION
   - Full-width banner with a final call to action
   - Urgency line (e.g. "Limited time offer", "Join 10,000+ users")

9. FOOTER
   - Brand name, tagline, and basic nav links
"""


def generate_landing_page(brief: str) -> str:
    print("\n🤖 Running Landing Page Agent...")

    if not brief or len(brief.strip()) < 20:
        print("⚠️  Warning: brief seems empty or too short. Landing page may be generic.")

    # ✅ FIX: format the prompt with the actual brief
    filled_prompt = LANDING_PAGE_PROMPT.format(brief=brief)

    result = ask_landing_llm(filled_prompt)

    # Strip accidental markdown fences from model output
    cleaned = result.strip()
    if cleaned.startswith("```"):
        lines = cleaned.split("\n")
        # Remove first and last fence lines
        lines = [l for l in lines if not l.strip().startswith("```")]
        cleaned = "\n".join(lines)

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/index.html", "w", encoding="utf-8") as f:
        f.write(cleaned)

    print("📁 Saved → outputs/index.html")
    return cleaned