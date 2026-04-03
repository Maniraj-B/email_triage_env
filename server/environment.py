from models import EmailAction, EmailObservation, EmailState
import random

class EmailEnv:

    def __init__(self):
        self.reset()

    def reset(self):
        self.tasks = [
            {
                "type": "easy",
                "email": "Customer: I want a refund, product damaged",
                "correct_class": "urgent"
            },
            {
                "type": "medium",
                "email": "Customer: Where is my order?",
                "correct_class": "normal"
            },
            {
                "type": "hard",
                "email": "Customer: I was double charged and no support responded",
                "correct_class": "urgent"
            }
        ]

        self.current_task = random.choice(self.tasks)
        self.step_count = 0
        self.done = False
        self.actions = []

        return EmailObservation(
            email_text=self.current_task["email"],
            step=0,
            history=[]
        )

    def step(self, action: EmailAction):
        self.step_count += 1

        # Save actions
        self.actions.append({
            "type": action.action_type,
            "content": action.content
        })

        reward = 0.0
        email = self.current_task["email"]
        correct_class = self.current_task["correct_class"]

        # 🔹 CLASSIFICATION
        if action.action_type == "classify":
            if action.content == correct_class:
                reward = 1.0
            else:
                reward = 0.2

        # 🔹 RESPONSE
        elif action.action_type == "respond":
            response = (action.content or "").lower()

            if "sorry" in response:
                reward = 1.0
                self.done = True
            else:
                reward = 0.2

        # 🔹 FORCE TERMINATION
        if self.step_count >= 3:
            self.done = True

        obs = EmailObservation(
            email_text=email,
            step=self.step_count,
            history=[a["type"] for a in self.actions]
        )

        return obs, reward, self.done, {}

    def state(self):
        return EmailState(
            step_count=self.step_count,
            done=self.done
        )

    # 🔥 CLEAN GRADER
    def grade_episode(self):
        classified_correctly = False
        responded_properly = False

        for action in self.actions:
            if action["type"] == "classify":
                if action["content"] == self.current_task["correct_class"]:
                    classified_correctly = True

            if action["type"] == "respond":
                if action["content"] and "sorry" in action["content"].lower():
                    responded_properly = True

        score = 0.0
        if classified_correctly:
            score += 0.5
        if responded_properly:
            score += 0.5

        return score