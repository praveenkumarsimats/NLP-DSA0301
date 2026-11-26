# Install: pip install openai
# Set your API key in the environment variable OPENAI_API_KEY.
# This example uses the OpenAI API; access to a GPT-3 model depends on account availability.
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
prompt = "Explain natural language processing in two simple sentences."
response = client.completions.create(
    model="gpt-3.5-turbo-instruct",
    prompt=prompt,
    max_tokens=100
)
print(response.choices[0].text.strip())
