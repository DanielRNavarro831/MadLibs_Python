

class Word:
    #########################################################################################################
    # Class Variables
    #########################################################################################################
    _parts_of_speech = ["ADJECTIVE", "VERB", "NOUN", "ADVERB", "NAME", "PLACE", "NUMBER"]
    _special_chars = ["!", "?", ".", ",", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "+", "=",
                      ":", ";", "'", "\"", "{", "}", "[", "]", "<", ">", "~", "`", "/", "\\", "|"]

    #########################################################################################################
    # Class Methods
    #########################################################################################################
    @classmethod
    def get_parts_of_speech(cls):
        return Word._parts_of_speech

    @classmethod
    def check_for_special_chars(cls, text: str):  # Checks if a special character is in text and returns it or Null
        for char in Word._special_chars:
            if char in text:
                return char
        return

    @classmethod
    def strip_text(cls, char: str, text_to_strip: str):  # Trims the char variable from the text provided
        trimmed_text = text_to_strip
        while True:
            if char in trimmed_text and len(trimmed_text) > 1:  # Won't trim if length is 1
                char_index = trimmed_text.index(char)
                trimmed_text = trimmed_text[:char_index] + trimmed_text[char_index+1:]
            else:
                break
        return trimmed_text

    #########################################################################################################
    # Constructor
    #########################################################################################################
    def __init__(self, text: str):
        while Word.check_for_special_chars(text):  # True if a special characters exists in text
            char = Word.check_for_special_chars(text)
            text = Word.strip_text(char, text)
        self.text = text.upper()
        self.is_request = self.check_if_part_of_speech()  # bool
        if self.is_request:
            self.request_type = self.get_request_type()  # "ADJECTIVE"
        else:
            self.request_type = "NONE"
        self.replacement_text = ""  # Becomes User Input if is_request

    #########################################################################################################
    # Self Methods
    #########################################################################################################
    def get_request_type(self):
        for word_type in Word._parts_of_speech:
            if self.text == word_type:
                return word_type  # "ADJECTIVE"
        return f"Error: No Request Type Found For: {self.text}"

    def set_replacement_text(self, replacement_text: str):
        self.replacement_text = replacement_text

    def check_if_part_of_speech(self):
        if self.text in Word._parts_of_speech:
            return True
        return False
