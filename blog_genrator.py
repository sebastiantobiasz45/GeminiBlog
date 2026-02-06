from google import genai

client = genai.Client(api_key="")


def generate_blog(paragraph_topic):
  response = client.models.generate_content(
      model="gemini-2.5-flash", contents="white a parahraph about the following topic. "+paragraph_topic
  )
  return response.text

print(generate_blog('WHy NYC is better than your city'))