import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"
HEADERS = {"Authorization": f"Bearer {os.getenv('HUGGINGFACE_API_KEY')}"}

def main():
    try:
        user_input = input("Enter your prompt: ")

        response = requests.post(API_URL, headers=HEADERS, json={"inputs": user_input})

        if response.status_code != 200:
            print("Error:", response.text)
            return

        print("\nResponse:\n", response.json())

    except Exception as e:
        print("Error:", str(e))

if __name__ == "__main__":
    main()