import random as rd

class App:
    def __init__(self):
        self.name = "App"
        self.version = "0.0.1"
        self.author = "nerdmecha"

    def run(self):
        print(f"Running {self.name} version {self.version} by {self.author}")
        print("Random number:", rd.randint(1, 100))

if __name__ == "__main__":
    app = App()
    app.run()