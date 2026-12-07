# agent.py
# Author: Kelly Lam

HANDOFF_WORDS = ["payment", "card", "wholesale", "allergic", "reaction"]
HANDOFF_REPLY = "I'm passing you to a human agent who can help you with that."
MAX_STEPS = 3


class SupportChatbot:
    """A support chatbot. The model decides. The toolbox checks every tool request."""

    def __init__(self, name, instructions, tools, model):
        """Set up one chatbot with its own name, instructions, tools, model, and history."""
        self.name = name
        self.instructions = instructions
        self.tools = tools
        self.model = model
        self.history = []

    def respond(self, user_message):
        """Answer one message. Handoff words never reach the model."""
        if self.needs_human(user_message):
            # The customer's words are never kept or sent to the model.
            self.history.append({"role": "user", "content": "(message not saved)"})
            self.history.append({"role": "assistant", "content": HANDOFF_REPLY})
            return HANDOFF_REPLY
        self.history.append({"role": "user", "content": user_message})
        for step in range(MAX_STEPS):
            decision = self.model.decide(
                self.instructions, self.history, self.tools.tool_list()
            )
            if decision is None:
                return "Sorry, I can't answer right now. Please ask our staff."
            if "tool" in decision:
                arguments = decision.get("arguments")
                if not isinstance(arguments, dict):
                    arguments = {}
                result = self.tools.run(decision["tool"], arguments, self.history)
                self.history.append(
                    {
                        "role": "tool",
                        "tool_name": decision["tool"],
                        "arguments": arguments,
                        "content": result,
                    }
                )
            else:
                self.history.append({"role": "assistant", "content": decision["text"]})
                return decision["text"]
        return "Sorry, I couldn't finish that. Please ask our staff."
        

    def choose_reply(self, user_message):
        """Pass payment questions to a person. Send everything else to the model."""
        if self.needs_human(user_message.lower()):
            return "I can't help with that here. I'm passing you to a human agent."
        return self.model_reply()

    def needs_human(self, message):
        """Return True if the message message has a handoff word or it has a card number in it."""
        digits = [letter for letter in message if letter.isdigit()]
        if len(digits) >= 13:
            return True
        for word in message.lower().split():
            word = word.strip("?.!,#")
            if word in HANDOFF_WORDS or word.rstrip("s") in HANDOFF_WORDS:
                return True
        return False

    def model_reply(self):
        """Ask the model. Run each tool it asks for, then ask again, up to a limit."""
        rounds = 0
        while rounds < MAX_STEPS:
            tool_list = self.tools.tool_list()
            decision = self.model.decide(self.instructions, self.history, tool_list)
            if decision is None:
                return "Sorry, I can't answer that right now. Please try again in a moment."
            if "text" in decision:
                return decision["text"]
            name = decision["tool"]
            arguments = decision["arguments"]
            result = self.tools.run(name, arguments, self.history)
            self.history.append(
                {
                    "role": "tool",
                    "tool_name": name,
                    "arguments": arguments,
                    "content": result,
                }
            )
            rounds += 1
        return "Sorry, I couldn't finish that. I'm passing you to a human agent."

    def count_user_messages(self):
        """Return how many messages the user has sent so far."""
        count = 0
        for message in self.history:
            if message["role"] == "user":
                count += 1
        return count
