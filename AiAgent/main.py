from agents.planner_agent import generate_brief
from agents.strategy_agent import generate_strategy
from agents.carousel_agent import generate_carousel
from agents.landing_page_agent import generate_landing_page
from agents.video_agent import generate_video_script
from utils.file_saver import save_text
from utils.video_generator import create_video_from_images
from agents.image_agent import generate_campaign_images
from agents.judge_agent import run_judge
import json
from utils.open_video_tool import prepare_video_assets



def main():
    print("\n🚀 AI Marketing Campaign Generator")
    idea = input("\nEnter product idea: ")

    brief = generate_brief(idea)
    save_text("campaign_brief.txt", brief)

    strategy = generate_strategy(brief)
    save_text("strategy.txt", strategy)

    carousel = generate_carousel(brief)
    save_text("carousel.txt", carousel)

    landing = generate_landing_page(brief)
    save_text("index.html", landing)

    video = generate_video_script(brief)
    save_text("video_script.txt", video)

    # generate_campaign_images(brief)
    #prepare_video_assets()

    # ⭐ NEW STEP — LLM AS JUDGE
    judge = run_judge(idea, brief, strategy, carousel, landing, video)

    evaluation_package = {
        "product_idea": idea,
        "judge_report": judge
    }

    save_text("evaluation.json", json.dumps(evaluation_package, indent=2))

    print("\n🧑‍⚖️ Evaluation saved → outputs/evaluation.json")
    print("\n🎉 Pipeline + Evaluation Complete!")


if __name__ == "__main__":
    main()
