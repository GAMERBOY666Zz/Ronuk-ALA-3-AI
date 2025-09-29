from flask import Flask, render_template, request, jsonify
from datetime import datetime
import random

app = Flask(__name__)

# Simple responses for the chatbot
responses = {
    "hello": ["Hello! 👋", "Hi there!", "Hey! How can I help you?"],
    "how are you": ["I'm doing great, thanks for asking!", "I'm good! How about you?"],
    "bye": ["Goodbye! 👋", "See you later!", "Bye! Have a great day!"],
    "thanks": ["You're welcome!", "No problem!", "Happy to help!"],
    "default": ["I'm not sure I understand. Can you rephrase that?", 
                "Interesting! Tell me more.", 
                "I'm still learning. Could you ask something else?"]
}

def get_bot_response(user_input):
    user_input = user_input.lower().strip()
    
    # Check for specific keywords
    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return random.choice(responses["hello"])
    elif any(word in user_input for word in ["how are you", "how do you do"]):
        return random.choice(responses["how are you"])
    elif any(word in user_input for word in ["bye", "goodbye", "see you"]):
        return random.choice(responses["bye"])
    elif any(word in user_input for word in ["thank", "thanks"]):
        return random.choice(responses["thanks"])
    else:
        return random.choice(responses["default"])

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/send_message', methods=['POST'])
def send_message():
    user_message = request.json['message']
    bot_response = get_bot_response(user_message)
    
    return jsonify({
        'user_message': user_message,
        'bot_response': bot_response,
        'timestamp': datetime.now().strftime("%H:%M")
    })

if __name__ == '__main__':
    app.run(debug=True)