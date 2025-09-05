import re

from apps.core.llmops.ask import InstructorWrapper
from apps.core.llmops.userinput import UserInput, AlphaNumeric


class MealCalories(InstructorWrapper):

    def __init__(self, method="text description"):
        super().__init__()
        self.method = method
        self.user_input = None

    def _get_prompt(self):
        text_description = str()
        if self.method == "text description":
            if self.user_input is None:
                raise ValueError("MealCalories text description requires user input")
            text_description = self.description_of_meal(self.user_input)
        return text_description + "How many calories do you estimate this to be?"

    def _get_system_prompt(self):
        return f"You are currently counting the estimated calories of a meal based on a {self.method}"

    def description_of_meal(self, description):
        description = UserInput(description, [AlphaNumeric()]).sanitize()
        return description
