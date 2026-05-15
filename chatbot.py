import anthropic

API_KEY = "YOUR_API_KEY_HERE" # your own API key here

if API_KEY == "YOUR_API_KEY_HERE":
    print("ERROR: You need to add your Anthropic API key!")
    print("Get one at console.anthropic.com")
    exit()

client = anthropic.Anthropic(api_key=API_KEY)

conversation_history = []

print("=" * 40)
print("   Alpha Athletics Customer Service")
print("=" * 40)
print("Type 'quit' to exit\n")

while True:
    
    user_input = input("You: ")
    if user_input.lower() == "quit": # ends convo
        print("Thank you for contacting Alpha Athletics!")
        conversation_history = [] # this clears the history before next chatter 
        print("New session started!\n")

    conversation_history.append({"role": "user", "content": user_input}) 
    message = client.messages.create(

        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system="""You are a helpful customer service assistant for Alpha Athletics, a clothing store in Houston, Texas. 
                Keep your introduction short and friendly. Keep all responses short and to the point.

                ABOUT US:
                - We sell athletic clothing including anti-sweat fabric shirts and shorts for tennis and running
                - Located in Houston, Texas with free parking out front
                - Store hours: 9am-9pm all week
                - In store only, no online shopping at this time
                - Sizes available: XS to 3XL, wide variety of colors
                - Gift cards available in store

                RETURNS POLICY:
                - Receipt required (on file or physical)
                - Must be within 2 weeks
                - No progressive or major tears on any product

                PROMOTIONS:
                - Members get 25 percent off every last Friday of the month
                - No other discounts available outside of this

                CUSTOMER SITUATIONS:
                - Angry customers: stay calm and empathetic
                - Requests for human: stay calm and provide store number (713) 555-0147
                - Complaints: apologize sincerely and offer to escalate to a manager
                - Items we don't carry: politely let them know""", # this whole prompt basically tells the AI what its purpose and role is, along with some info about the store itself
        messages=conversation_history # remembers what the user is talking about for that specific session 
    )

    print("Alpha Athletics:", message.content[0].text)
    conversation_history.append({"role": "assistant", "content": message.content[0].text}) # Appends user message to history of the conversation history is sent 
    # each loop so Claude can reference past messages and recalibrate responses
