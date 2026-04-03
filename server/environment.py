from server.models import EmailAction, EmailObservation, EmailState
import random

class EmailEnv:

    def __init__(self):
        self.reset()

    def reset(self):
        self.inbox = [
            {"text": "Refund request for damaged product", "priority": "high"},
            {"text": "Where is my order?", "priority": "medium"},
            {"text": "Thanks for the service", "priority": "low"},
        ]

        random.shuffle(self.inbox)

        self.step_count = 0
        self.done = False
        self.actions = []
        self.current_index = 0

        return EmailObservation(
            email_text=self.inbox[self.current_index]["text"],
            step=0,
            history=[]
        )

    def step(self, action: EmailAction):
        self.step_count += 1

        current_email = self.inbox[self.current_index]
        reward = 0.0

        self.actions.append({
            "type": action.action_type,
            "content": action.content,
            "email": current_email["text"]
        })

        # 🔹 PRIORITY DECISION
        if action.action_type == "classify":
            if current_email["priority"] == "high" and action.content == "urgent":
                reward = 1.0
            elif current_email["priority"] == "medium" and action.content == "normal":
                reward = 1.0
            else:
                reward = 0.2

        # 🔹 RESPONSE
        elif action.action_type == "respond":
            response = (action.content or "").lower()

            if "sorry" in response:
                reward = 1.0
            else:
                reward = 0.2

            # move to next email
            self.current_index += 1

            if self.current_index >= len(self.inbox):
                self.done = True

        obs = EmailObservation(
            email_text=self.inbox[self.current_index]["text"] if not self.done else "",
            step=self.step_count,
            history=[a["type"] for a in self.actions]
        )

        return obs, reward, self.done, {}

    def state(self):
        return EmailState(
            step_count=self.step_count,
            done=self.done
        )

    def grade_episode(self):
        score = 0.0
        total = len(self.inbox)

        for action in self.actions:
            if action["type"] == "classify":
                if "refund" in action["email"].lower() and action["content"] == "urgent":
                    score += 0.3
                elif "order" in action["email"].lower() and action["content"] == "normal":
                    score += 0.3

            if action["type"] == "respond":
                if action["content"] and "sorry" in action["content"].lower():
                    score += 0.7 / total

        return min(score, 1.0)