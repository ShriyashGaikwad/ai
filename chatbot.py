def chatbot():
    # Knowledge base: Dictionary of intents and responses
    responses = {
        "hi": "Hello! Welcome to our Tech Support. How can I help you today?",
        "hello": "Hi there! How can I assist you?",
        "status": "You can check your order status by entering your Order ID.",
        "hours": "We are open from 9 AM to 6 PM, Monday to Friday.",
        "refund": "Refunds usually take 5-7 business days to process.",
        "name": "I am TechBot, your automated customer assistant.",
        "bye": "Thank you for reaching out. Have a great day!",
        "thanks": "You're welcome! Is there anything else?"
    }

    print("--- TechSupport Chatbot (type 'bye' to exit) ---")

    while True:
        # Get user input and normalize it
        user_input = input("You: ").lower().strip()

        # Exit condition
        if user_input == "bye" or "bye" in user_input:
            print(f"Bot: {responses['bye']}")
            break

        # Greedy keyword matching
        found_response = False
        for keyword in responses:
            if keyword in user_input:
                print(f"Bot: {responses[keyword]}")
                found_response = True
                break
        
        # Fallback for unknown queries
        if not found_response:
            print("Bot: I'm sorry, I didn't quite catch that. Could you please rephrase?")

# Run the chatbot offline
if __name__ == "__main__":
    chatbot()