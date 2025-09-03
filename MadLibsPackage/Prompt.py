import random
from MadLibsPackage.Word import Word


class Prompt:
    _prompt1 = "My ADJECTIVE NOUN is really ADJECTIVE"
    _prompt2 = "I can VERB a NOUN NUMBER times in a single NOUN"

    @classmethod
    def build_request_dict(cls):  # request_dict{"ADJECTIVE": [], "NOUN": []...}
        request_dict = {}
        for request_Type in Word.get_parts_of_speech():
            request_dict[request_Type] = []
        return request_dict

    @classmethod
    def get_prompt(cls, prompt_id=None):  # Returns a random or selected prompt
        if prompt_id:  # Debug/User selected prompt
            rando = prompt_id
        else:
            rando = random.randint(1, 2)  # Randomizes selected prompt
        if rando == 1:
            return Prompt._prompt1
        elif rando == 2:
            return Prompt._prompt2
        return Prompt._prompt1

    def __init__(self):
        self.prompt_text = Prompt.get_prompt()  # "My ADJECTIVE NOUN is such a..."
        self.prompt_words = self.get_prompt_words()  # [WordObj, WordObj...]
        self.prompt_requests = self.get_prompt_requests()  # {"ADJECTIVES": [WordObj, WordObj,...]}

    def get_prompt_requests(self):  # Returns requests_dict{"ADJECTIVE": [WordObj, WordObj]...}
        requests_dict = Prompt.build_request_dict()
        for word in range(len(self.prompt_words)):
            if self.prompt_words[word].is_request:
                request_type = self.prompt_words[word].request_type
                requests_dict[request_type].append(self.prompt_words[word])
        return requests_dict

    def get_prompt_words(self):  # Returns an array of word objects
        words_array = self.prompt_text.split(" ")
        word_obj_array = []
        for word in words_array:
            word = Word(word)
            word_obj_array.append(word)
        return word_obj_array

    def get_replacement_text(self):  # Gets User input for prompt requests
        for part_of_speech in self.prompt_requests.keys():
            for word in range(len(self.prompt_requests[part_of_speech])):
                while True:
                    request_string = f"Please provide 1 {part_of_speech}:\n"
                    replacement_text = input(request_string)
                    if replacement_text:
                        break
                self.prompt_requests[part_of_speech][word].replacement_text = replacement_text

    def replace_prompt_requests(self):
        for part_of_speech in self.prompt_requests.keys():  # For each part of Speech
            for word in range(len(self.prompt_requests[part_of_speech])):  # For each requested word
                replacement_text = self.prompt_requests[part_of_speech][word].replacement_text
                self.prompt_text = self.replace_word(part_of_speech, replacement_text)  # Replace the word

    def replace_word(self, word_to_replace: str, replacement_text: str):
        i = self.prompt_text.find(word_to_replace)  # First index in string
        front_text = self.prompt_text[:i]  # Text UP TO the index
        back_text = self.prompt_text[i + len(word_to_replace):]  # Text AFTER the word we're replacing
        madlib = front_text + replacement_text + back_text
        return madlib
