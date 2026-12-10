
import os
import json

from groq import Groq
from budget_utils import allocate_budget


def generate_recommendations(campaign):
    """
    Generate advertising platform recommendations using Groq AI.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "API key not found. Please check your .env file."
        )

    client = Groq(api_key=api_key)

    product = campaign["product"]
    category = campaign["category"]
    audience = campaign["audience"]
    budget = campaign["budget"]
    goal = campaign["goal"]

    prompt = f"""
    You are an expert digital marketing consultant.

    Analyze this advertising campaign:

    Product: {product}
    Category: {category}
    Target Audience: {audience}
    Advertising Budget: ₹{budget}
    Campaign Goal: {goal}

    Recommend exactly 3 suitable advertising platforms.

    Consider Instagram, Facebook, Google Ads,
    YouTube, LinkedIn and Pinterest.

    Return ONLY valid JSON.
    Do not include markdown code blocks.

    Use this JSON structure:

    {{
        "campaign_overview": "Brief campaign summary",
        "platforms": [
            {{
                "name": "Platform name",
                "rank": 1,
                "reason": "Why this platform is suitable",
                "ad_formats": ["Format 1", "Format 2"],
                "budget": 4000
            }}
        ],
        "additional_tips": [
            "Practical marketing tip 1",
            "Practical marketing tip 2"
        ]
    }}

    IMPORTANT:
    - Recommend exactly 3 platforms.
    - Rank platforms from 1 to 3.
    - Budget amounts must be whole numbers.
    - Total platform budgets must equal ₹{budget}.
    - Match recommendations to the campaign.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=1500,
        response_format={"type": "json_object"}
    )

    recommendation = json.loads(
        response.choices[0].message.content
    )

    # Validate AI response

    platforms = recommendation["platforms"]

    if len(platforms) != 3:
        raise ValueError(
            "AI did not return exactly 3 platforms."
        )

    for platform in platforms:

        if type(platform["budget"]) is not int:
            raise ValueError(
                "Invalid budget value received."
            )

        if platform["budget"] < 0:
            raise ValueError(
                "Negative budget allocation received."
            )

    # Correct budget allocation

    recommendation["platforms"] = allocate_budget(
        platforms,
        budget
    )

    return recommendation
