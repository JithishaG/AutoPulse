
import requests
import re

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"


# -----------------------------------------
# 1. CLEAN MARKDOWN SYMBOLS
# -----------------------------------------

def clean_digest(text):

    # Remove Markdown heading symbols
    text = re.sub(r"(?m)^#{1,6}\s*", "", text)

    # Remove bold and italic formatting
    text = text.replace("**", "")
    text = text.replace("__", "")
    text = text.replace("*", "")

    return text.strip()


# -----------------------------------------
# 2. SELECT DIVERSE ARTICLES
# -----------------------------------------

def select_diverse_articles(articles, limit=5):

    selected = []
    source_counts = {}
    seen_titles = []

    stop_words = {
        "the", "a", "an", "and", "or", "of", "for",
        "to", "in", "on", "with", "its", "is", "are",
        "new", "says", "said", "has", "have", "from"
    }

    for article in articles:

        source = article["source"]
        title = article["title"].lower()

        words = {
            word for word in re.findall(r"[a-z0-9]+", title)
            if word not in stop_words
        }

        if source_counts.get(source, 0) >= 3:
            continue

        duplicate = False

        for previous_words in seen_titles:

            common_words = words & previous_words
            smaller_size = min(len(words), len(previous_words))

            if smaller_size > 0:

                similarity = len(common_words) / smaller_size

                if similarity >= 0.4:
                    duplicate = True
                    break

        if duplicate:
            continue

        selected.append(article)
        seen_titles.append(words)

        source_counts[source] = source_counts.get(source, 0) + 1

        if len(selected) >= limit:
            break

    return selected


# -----------------------------------------
# 3. VALIDATE SOURCE LINKS
# -----------------------------------------

def normalize_link(link):

    return link.strip().rstrip(".,;:!?)").rstrip("/")


def validate_digest_links(digest, articles):

    allowed_links = {
        normalize_link(article["link"])
        for article in articles
    }

    found_links = re.findall(
        r'https?://[^\s\]\[<>"\']+',
        digest
    )

    found_links = {
        normalize_link(link)
        for link in found_links
    }

    invalid_links = found_links - allowed_links

    if invalid_links:

        return False, (
            "Unverified links found: " + str(invalid_links)
        )

    if not found_links:

        return False, "No source links found in the digest."

    return True, "All generated source links verified."


# -----------------------------------------
# 4. CHECK DIGEST QUALITY
# -----------------------------------------


def check_digest_quality(digest, articles):

    issues = []

    expected_highlights = min(5, len(articles))

    highlight_count = len(re.findall(
        r"(?m)^###\s+1\.\d+\s+",
        digest
    ))

    if highlight_count != expected_highlights:

        issues.append(
            f"Expected {expected_highlights} highlights, "
            f"found {highlight_count}"
        )

    idea_count = len(re.findall(
        r"(?m)^###\s+3\.\d+\s+",
        digest
    ))

    if idea_count != 3:

        issues.append(
            f"Expected 3 social media ideas, found {idea_count}"
        )

    trends_match = re.search(
        r"(?ms)^##\s+2\..*?(?=^##\s+3\.|\Z)",
        digest
    )

    if not trends_match:

        issues.append("Industry trends section missing")

    else:

        trends_section = trends_match.group()

        trend_blocks = re.findall(
            r"(?ms)^###\s+2\.\d+.*?(?=^###\s+2\.\d+|\Z)",
            trends_section
        )

        stop_words = {
            "the", "a", "an", "and", "or", "of", "for",
            "to", "in", "on", "with", "its", "is", "are",
            "new", "says", "said", "has", "have", "from",
            "ev", "electric", "vehicle", "vehicles",
            "car", "cars", "automotive", "industry"
        }

        for trend in trend_blocks:

            heading = re.search(
                r"(?m)^###\s+2\.\d+.*",
                trend
            )

            trend_name = heading.group().strip() if heading else "Unnamed trend"

            support_match = re.search(
                r"(?im)^-\s*Supporting article numbers?:\s*(.*)",
                trend
            )

            if not support_match:

                issues.append(
                    f"{trend_name}: Supporting article numbers missing"
                )
                continue

            numbers = [
                int(number)
                for number in re.findall(
                    r"\d+",
                    support_match.group(1)
                )
            ]

            numbers = list(set(numbers))

            if len(numbers) < 2:

                issues.append(
                    f"{trend_name}: A trend requires at least two articles"
                )
                continue

            if any(
                number < 1 or number > len(articles)
                for number in numbers
            ):

                issues.append(
                    f"{trend_name}: Invalid article numbers"
                )
                continue

            related = False

            for i in range(len(numbers)):

                for j in range(i + 1, len(numbers)):

                    first_title = articles[
                        numbers[i] - 1
                    ]["title"].lower()

                    second_title = articles[
                        numbers[j] - 1
                    ]["title"].lower()

                    first_words = {
                        word for word in re.findall(
                            r"[a-z0-9]+",
                            first_title
                        )
                        if word not in stop_words
                    }

                    second_words = {
                        word for word in re.findall(
                            r"[a-z0-9]+",
                            second_title
                        )
                        if word not in stop_words
                    }

                    common_words = first_words & second_words

                    if len(common_words) >= 2:

                        related = True
                        break

                if related:
                    break

            if not related:

                issues.append(
                    f"{trend_name}: Supporting articles do not "
                    "share enough specific title keywords"
                )

    if issues:

        return False, issues

    return True, ["All quality checks passed."]


# -----------------------------------------
# 5. GENERATE DAILY INDUSTRY DIGEST
# -----------------------------------------

def generate_digest(articles):

    if not articles:

        return "No automotive news articles found."

    articles = select_diverse_articles(
        articles,
        limit=5
    )

    if not articles:

        return "No automotive news articles found."

    news_content = ""

    for index, article in enumerate(articles, start=1):

        news_content += f"""
ARTICLE {index}

Source: {article['source']}
Title: {article['title']}
Published: {article['published']}
Summary: {article['summary']}
Original Link: {article['link']}
"""

    prompt = f"""
You are AutoPulse, a professional automotive
and electric vehicle industry intelligence agent.

Use ONLY the information provided in the articles below.

NEWS ARTICLES:

{news_content}

STRICT ACCURACY RULES:

1. Do not invent facts, figures, specifications,
   company announcements or events.

2. Do not make assumptions beyond the article information.

3. Do not use outside knowledge.

4. Every news highlight must correspond to
   one of the supplied articles.

5. Use the exact source name and original link
   provided for each article.

6. If an article does not provide enough information,
   clearly mention that information is limited.

7. Do not describe a vehicle as launched, released
   or available unless the article confirms it.

8. Avoid repeating the same news story.

9. Do not create or modify article URLs.

OUTPUT FORMAT:

# AutoPulse Daily Industry Digest

## 1. Five Important News Highlights

Provide exactly {len(articles)} highlights.

Use this exact heading format:

### 1.1 [Headline]

- Source:
- Published date:
- Summary:
- Industry significance:
- Original article link:

Continue numbering the highlights.

## 2. Important Industry Trends

Identify up to three meaningful industry trends
directly supported by the supplied articles.

STRICT RULES:

1. Every trend must be supported by at least TWO
   articles discussing the SAME subject.

2. Do not connect articles merely because they
   mention the automotive or EV industry.

3. Do not combine different companies, technologies
   or market topics without direct evidence.

4. Never invent partnerships or collaborations.

5. Do not claim that one company uses another
   company's technology unless the articles confirm it.

6. If only one article supports a topic, do not
   present it as an industry trend.

7. If there are not enough related articles,
   provide fewer trends.

8. It is acceptable to report:
   "Insufficient related articles to identify
   additional industry trends."

For every trend include:

- Trend title
- Supporting article numbers
- Evidence connecting those articles
- Industry significance

## 3. Social Media Content Ideas

Provide exactly three creative content ideas.

Use this exact heading format:

### 3.1 [Content Idea Title]
### 3.2 [Content Idea Title]
### 3.3 [Content Idea Title]

Rules:

- Ideas must be based on the supplied articles.
- Never invent vehicle specifications or prices.
- Do not present predictions as confirmed facts.
- Clearly label suggestions as content ideas,
  not actual company announcements.

FINAL CHECK:

- Include all requested news highlights.
- No invented facts.
- Correct source names.
- Original article links only.
- Simple professional English.
"""

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a factual automotive news "
                            "summarizer. Follow the supplied "
                            "article evidence strictly."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "stream": False,
                "options": {
                    "temperature": 0.2
                }
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        # Keep the original response for validation
        raw_digest = result["message"]["content"]

        # Validate source links before cleaning
        is_valid, validation_message = validate_digest_links(
            raw_digest,
            articles
        )

        if not is_valid:

            return (
                "SOURCE VALIDATION FAILED:\n"
                + validation_message
            )

        print("\nSource validation:", validation_message)

        # Check quality before removing Markdown
        quality_passed, quality_messages = check_digest_quality(
            raw_digest,
            articles
        )

        print("\n========== QUALITY REPORT ==========")

        for message in quality_messages:
            print(message)

        if not quality_passed:

            print("\nRemoving unsupported industry trends...")

            raw_digest = re.sub(
                r"(?ms)^##\s+2\..*?(?=^##\s+3\.|\Z)",
                (
                    "## 2. Important Industry Trends\n\n"
                    "Insufficient related articles to identify "
                    "reliable industry trends.\n\n"
                ),
                raw_digest
            )

            final_digest = clean_digest(raw_digest)

            return final_digest

    except requests.exceptions.RequestException as error:

        return f"AI connection error: {error}"

    except (KeyError, ValueError) as error:

        return f"AI response error: {error}"
