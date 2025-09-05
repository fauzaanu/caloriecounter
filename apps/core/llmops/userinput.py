import re

from apps.core.llmops.sanitization import SanitizationMethod


class AlphaNumeric(SanitizationMethod):
    def __init__(self):
        super().__init__()
        self.method = "az10"

    def sanitize(self, text):
        text = re.sub(r'[^a-zA-Z0-9]', '', text)
        return text


class UserInput:
    def __init__(self, user_input, methods: list[SanitizationMethod]):
        self.user_input = user_input
        self.methods = methods

    def sanitize(self):
        for method in self.methods:
            self.user_input = method.sanitize(self.user_input)
        return self.user_input
