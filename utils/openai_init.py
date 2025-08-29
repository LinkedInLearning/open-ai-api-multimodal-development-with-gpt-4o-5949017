import os
from openai import OpenAI
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

def openai_init():
    """
    Initialize the OpenAI client object using GitHub Models.

    For Codespaces:
    `GITHUB_TOKEN`: Automatically defined as environment variable.

    For local development:
    `GITHUB_TOKEN`: Add your GitHub Personal Access Token to the `.env` file from here: https://github.com/settings/personal-access-tokens/new

    Returns:
    obj: The OpenAI client object.
    """
    token = os.environ.get["GITHUB_TOKEN"]
    endpoint = "https://models.github.ai/inference"

    client = OpenAI(
        base_url=endpoint,
        api_key=token,
    )
    
    """
    If using OpenAI API:
    Comment out the code above and uncomment the line below
    """
    # client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    
    return client