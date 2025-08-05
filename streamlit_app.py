import streamlit as st
from recipe_generator import recipe_ideas

st.set_page_config(page_title="AI Recipe Generator", layout="centered")
st.title("AI Recipe Generator")
st.markdown("Enter ingredients you have, and get creative recipe suggestions!")

# Input: Ingredients as comma-separated text
ingredient_input = st.text_input("Enter ingredients (comma-separated):", "")

# Input: Number of recipes
num_recipes = st.slider("How many recipes would you like?", min_value=1, max_value=5, value=3)

# Button
if st.button("Generate Recipes"):
    if not ingredient_input.strip():
        st.warning("Please enter at least one ingredient.")
    else:
        ingredients = [i.strip() for i in ingredient_input.split(",") if i.strip()]
        with st.spinner("Cooking up ideas..."):
            result = recipe_ideas(ingredients, num_recipes)
            st.success("Recipes generated!")
            st.markdown("### Suggested Recipes")
            st.markdown(result)