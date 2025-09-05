import tempfile
from datetime import datetime
from typing import List

import instructor
from instructor import Image
from litellm import completion
from litellm.types.completion import ChatCompletionMessageParam, ChatCompletionSystemMessageParam, \
    ChatCompletionUserMessageParam


class InstructorWrapper:

    def __init__(self):
        self.model = "gemini/gemini-2.5-flash-preview-05-20"
        self.mode = instructor.Mode.OPENROUTER_STRUCTURED_OUTPUTS

    def _get_client(self, provider="gemini"):
        client = instructor.from_litellm(completion, mode=self.mode)
        return client

    def _get_prompt(self):
        return "YOU ARE A HELPFUL ASSISTANT"

    def _get_system_prompt(self):
        return "YOU ARE A HELPFUL ASSISTANT"

    def _form_messages(self, system, prompt, images):
        prompts = [prompt]
        for image in images:
            prompts.append(image)

        messages: List[ChatCompletionMessageParam] = [
            ChatCompletionSystemMessageParam(role="system", content=system),
            ChatCompletionUserMessageParam(role="user", content=prompts),
        ]
        return messages

    def _preprocess_image(self, reference_file):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            for chunk in reference_file.chunks():
                tmp.write(chunk)
            tmp_path = tmp.name

        reference_img = Image.from_path(path=tmp_path)
        return reference_img.to_openai(mode=self.mode)

    def ask(self, reference_image, response_model):
        reference_img = self._preprocess_image(reference_image)

        client = self._get_client()
        system_prompt = self._get_system_prompt()
        prompt = self._get_prompt()
        messages = self._form_messages(system_prompt, prompt, [reference_img])

        try:
            response = client.chat.completions.create(model=self.model, response_model=response_model,
                                                      messages=messages, max_retries=0)
        except:
            raise

        return response
