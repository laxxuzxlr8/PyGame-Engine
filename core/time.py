class Time:
    def __init__(self):
        self.dt = 0
        
    def update(self, dt_ms):
        self.dt = dt_ms / 1000