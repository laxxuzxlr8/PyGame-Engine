class EntityManager:
    def __init__(self):
        self.entities = []
        
    def add(self, entity):
        self.entities.append(entity)
        
    def update(self, ctx):
        for e in self.entities:
            if e.active:
                e.update(ctx)
                
    def draw(self, surface):
        for e in self.entities:
            if e.visible:
                e.draw(surface)