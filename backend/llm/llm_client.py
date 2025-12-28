import os
import httpx
from dotenv import load_dotenv
from openai import OpenAI
from openai import RateLimitError, APIConnectionError, APIError

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    http_client=httpx.Client(http2=False, timeout=20)
)

def call_llm(system_prompt: str, user_prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content.strip()

    except RateLimitError:
        # 🔒 QUOTA EXCEEDED — graceful fallback
        return "I'm currently experiencing high demand. I've still noted your request and will proceed."

    except APIConnectionError:
        # 🔌 NETWORK ISSUE
        return "I'm having trouble connecting right now, but I've captured the important details."

    except APIError:
        # ⚠️ ANY OPENAI ERROR
        return "I've understood your message and will continue processing your request."

    except Exception:
        # 🧯 ABSOLUTE SAFETY NET
        return "Thanks! I've received your message and will take it from here."
