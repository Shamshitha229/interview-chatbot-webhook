from flask import Flask, request, jsonify
import openai

# -----------------------------
#  ENTER YOUR OPENAI API KEY
# -----------------------------
openai.api_key = "YOUR_OPENAI_API_KEY"

app = Flask(__name__)

@app.post("/webhook")
def webhook():
    req = request.get_json()

    # User message from Dialogflow
    user_msg = req["queryResult"]["queryText"]

    # AI prompt
    prompt = f"You are an expert job interview trainer. Answer this question clearly and professionally:\n\n{user_msg}"

    # Generate answer using OpenAI
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    bot_reply = response["choices"][0]["message"]["content"]

    # Send reply back to Dialogflow
    return jsonify({
        "fulfillmentText": bot_reply
    })

if __name__ == "__main__":
    app.run(port=5000)
