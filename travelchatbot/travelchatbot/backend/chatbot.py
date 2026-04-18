from openai import OpenAI
from config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class TravelChatbot:
    """
    Handles conversation with OpenAI model.
    """

    def __init__(self):
        self.system_prompt = """
        You are a smart travel assistant.
        Help users plan trips based on:
        - budget
        - duration
        - preferences

        Always respond in a helpful and friendly tone.
        """

    def generate_response(self, user_input: str, context: str = "") -> str:
        """
        Generate AI response
        """

        try:
            messages = [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_input}
            ]

            if context:
                messages.append({
                    "role": "assistant",
                    "content": f"Additional info: {context}"
                })

            response = client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=messages,
                max_tokens=settings.MAX_TOKENS,
                temperature=settings.TEMPERATURE
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error: {str(e)}"


# Singleton instance
chatbot = TravelChatbot()


if __name__ == "__main__":
    while True:
        query = input("You: ")
        reply = chatbot.generate_response(query)
        print("Bot:", reply)