import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def main():
    try:
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

        model = genai.GenerativeModel("gemini-pro")

        user_input = input("Enter your prompt: ")

        response = model.generate_content(user_input)

        print("\nResponse:\n", response.text)

    except Exception as e:
        print("Error:", str(e))

if __name__ == "__main__":
    main()