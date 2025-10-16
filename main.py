from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from a .env file if present

def main():
    print("Hello from langchain-learning!")
    print(os.environ.get("OPENAI_API_KEY", "No API Key found"))


if __name__ == "__main__":
    main()
