from MadLibsPackage.Prompt import Prompt


class Game:
    def __init__(self):
        p = Prompt()
        p.get_replacement_text()
        p.replace_prompt_requests()
        print(p.prompt_text)


a = Game()
