from google import genai

client = genai.Client()

print("Connecting to Gemini...")

try:
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Reply with only the word SUCCESS"
    )

    print("Gemini API connection successful!")
    print("Response:", response.output_text)

except Exception as e:
    print("Error:", repr(e))

finally:
    client.close()
