class bird:
    def __init__(self):
        print("Bird Is Ready")
    def who(self):
        print("Bird")
    def swim(self):
        print("Swim Faster")
class penguin(bird):
    def __init__(self):
        super().__init__()
        print("Penguin is Ready")
    def who(self):
        print("Penguin")
    def run(self):
        print("Run Faster")
obj = penguin()
obj.who()
obj.swim()
obj.run()