import argparse

PROMPT_TEMPLATE = """
Role: Expert Copywriter
Task: Write 3 variations of Facebook Ad copy for the product '{product}'.
Target Audience: {audience}
Tone: {tone}
Constraints: Include a clear Call to Action (CTA).
"""

def generate_marketing_copy(product, audience, tone="Persuasive"):
    print(f"Generating copy for {product} targeting {audience} in {tone} tone...")
    # Mocking OpenAI response
    return f"Variation 1: Level up your {product} game today!"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--product", type=str, required=True)
    parser.add_argument("--audience", type=str, default="General")
    parser.add_argument("--tone", type=str, default="Persuasive")
    
    args = parser.parse_args()
    copy = generate_marketing_copy(args.product, args.audience, args.tone)
    print(copy)
