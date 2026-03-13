from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key="")
try:
    response = client.models.generate_content(
        model="gemini-2.0-flash",  # You can use 2.0 Flash for better speed/performance
        contents="Explain how AI works in a few words",
    )
    print(response.text)
except Exception as e:
    print(f"Error: {e}")


# import google.generativeai as genai

# # Correct argument name is 'api_key'
# genai.configure(api_key="AIzaSyCuL9I9kl19AyOWRMPmCNrYMh-TizKtIn4")

# # Initialize the model
# model = genai.GenerativeModel("gemini-1.5-flash")

# try:
#     response = model.generate_content("Explain AI in one sentence.")
#     print(response.text)
# except Exception as e:
#     print(f"Error: {e}")






