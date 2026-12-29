
from src.news_collector import collect_news
from src.summarizer import generate_digest
from datetime import datetime
import os


print("\n========== AUTOPULSE ==========")

articles = collect_news()

if articles:

    print("\nGenerating AI Daily Digest...\n")

    digest = generate_digest(articles)

    print("\n========== DAILY DIGEST ==========\n")
    print(digest)

    # Check for generation or validation errors
    error_messages = (
        "SOURCE VALIDATION FAILED:",
        "AI connection error:",
        "AI response error:",
        "No automotive news articles found."
    )

    if digest.startswith(error_messages):

        print(
            "\nDigest was not saved because "
            "generation or validation failed."
        )

    else:

        # Create output folders
        os.makedirs("output", exist_ok=True)

        archive_folder = os.path.join(
            "output",
            "archive"
        )

        os.makedirs(archive_folder, exist_ok=True)

        # Generate filename
        filename = datetime.now().strftime(
            "AutoPulse_Digest_%Y-%m-%d.md"
        )

        filepath = os.path.join(
            "output",
            filename
        )

        archive_path = os.path.join(
            archive_folder,
            filename
        )

        # Generate timestamp
        generated_time = datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        )

        # Save daily digest
        with open(filepath, "w", encoding="utf-8") as file:

            file.write("# AutoPulse Daily Digest\n\n")
            file.write(
                f"**Generated on:** {generated_time}\n\n"
            )
            file.write(digest)

        # Save archive copy
        with open(archive_path, "w", encoding="utf-8") as file:

            file.write("# AutoPulse Daily Digest\n\n")
            file.write(
                f"**Generated on:** {generated_time}\n\n"
            )
            file.write(digest)

        print(f"\nDigest saved: {filepath}")
        print(f"Archive saved: {archive_path}")

else:

    print("No news articles collected.")
