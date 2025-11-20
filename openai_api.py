# openai_api.py
import os
import replicate

class OpenAIHandler:
    def __init__(self):
        self.client = replicate.Client(api_token=os.getenv("r8_PVSOvLngEKkVIScqPmQqcwnhGnemMsk3fYf6P"))
    
    def generate_text(self, prompt, model="meta-llama/Llama-2-7b-chat-hf", max_tokens=200):
        """
        Generate text using Replicate (Llama 2/3 models).
        """
        output = self.client.run(
            model,
            input={"prompt": prompt, "max_length": max_tokens}
        )
        return output

