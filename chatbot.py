def basic_chatbot():
    print("chatbot: Hi! Iam a simple rule-based  chatbot. 'bye' to exit.")
    while True:

        #get user input and convert to lower case for easier matching
        
        user_input = input("you: ").lower().strip()

        #rule_based logic

        if "hello" in user_input or "hi" in user_input:
            print("chatbot: Hi!")
        elif "how are you" in user_input:
            print("chatbot: Iam fine,thankyou!")
        elif "bye" in user_input:
            print("chatbot: Goodbye!")
            break #exit the loop

        else:
            print("chatbot:I'm sorr, I don't understand that.Try 'hello' or 'how are you'.")
if __name__=="__main__":
    basic_chatbot()

        
