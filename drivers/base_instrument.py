
# connect
# configure

class BaseInstrument:
    def __init__(self, name):
        self.name = name
        self.connected = False

    def connect(self):
        self.connected = True
        print(f"{self.name} connected.")
    
    def configure(self, **kwargs):
        print(f"{self.name} configured with {kwargs}")