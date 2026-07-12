from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
# from secret_key import openapi_key
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
     temperature=0.7,
)

# llm = ChatOpenAI(
#     model="gpt-4.1-mini",
#     api_key=openapi_key,
#     temperature=0.7,
# )

# Prompt 1
restaurant_prompt = PromptTemplate.from_template(
    "I want to open a restaurant for {cuisine} food. Suggest one fancy restaurant name."
)

# Prompt 2
menu_prompt = PromptTemplate.from_template(
    "Suggest 10 menu items for the restaurant named {restaurant_name}. Return them as a comma-separated list."
)

restaurant_chain = restaurant_prompt | llm
menu_chain = menu_prompt | llm


def generate_restaurant_name_and_items(cuisine):
    # Generate restaurant name
    restaurant_response = restaurant_chain.invoke({"cuisine": cuisine})

    restaurant_name = restaurant_response.content.strip()

    # Generate menu
    menu_response = menu_chain.invoke(
        {"restaurant_name": restaurant_name}
    )

    return {
        "restaurant_name": restaurant_name,
        "menu_items": menu_response.content,
    }


if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))