import os
from openai import OpenAI
from dotenv import load_dotenv

# Load OpenAI key from .env
load_dotenv()
client = OpenAI()

def recipe_ideas(ingredients: list, num_recipes: int = 3) -> str:
    """Suggest recipes based on available ingredients."""
    if not ingredients:
        return "Error: No ingredients provided."
    if num_recipes < 1:
        return "Error: Number of recipes must be at least 1."

    try:
        prompt = f"Suggest {num_recipes} creative recipes using these ingredients: {', '.join(ingredients)}"
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating recipes: {str(e)}"

# Example usage
if __name__ == "__main__":
    ingredients = ["chicken", "garlic", "spinach"]
    print("Recipe Suggestions:")
    print(recipe_ideas(ingredients, num_recipes=3))