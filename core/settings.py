import json
import os

class Settings:
    FILE_PATH = "settings.json"
    
    def __init__(self):
        self._set_defaults()
        
    def _set_defaults(self):    
        # General
        self.difficulty = "normal"
        self.language = "en"
        
        # Video
        self.resolution = (1280, 720)
        self.fullscreen = False
        self.fps = 60
        self.vsync = True
        
        #Audio
        self.master = 1.0
        self.music = 1.0
        self.sfx = 1.0
        self.ui = 1.0
        self.muted = False
        
        #Controls
        self.controls = {
            "move_up": "w",
            "move_down": "s",
            "move_left": "a",
            "move_right": "d",
            "confirm": "return",
            "cancel": "escape",
        }
        
    def to_dict(self):
        return{
            "general": {
                "difficulty": self.difficulty,
                "languages": self.language
            },
            "video": {
                "resolution": self.resolution,
                "fullscreen": self.fullscreen,
                "fps": self.fps,
                "vsync": self.vsync,
            },
            "audio": {
                "master": self.master,
                "music": self.music,
                "sfx": self.sfx,
                "ui": self.ui,
                "muted": self.muted
            },
            "controls": self.controls
        }
        
    def from_dict(self, data):
        try:
            general = data.get("general", {})
            self.difficulty = general.get("difficulty", "normal")     
            self.language = general.get("language", "en")        
            
            video = data.get("video", {})
            res = video.get("resolution", [1280, 720])
            self.resolution = (res[0], res[1])
            self.fullscreen = video.get("fullscreen", False)
            self.vsync = video.get("vsync", True)
            
            audio = data.get("audio", {})
            self.master = audio.get("master", 1.0)
            self.music = audio.get("music", 1.0)
            self.sfx = audio.get("sfx", 1.0)
            self.ui = audio.get("ui", 1.0)
            self.muted = audio.get("muted", False)

            self.controls = data.get("controls", self.controls)
            
        except Exception:
            self._set_defaults()
            
    def load(self):
        if not os.path.exists(self.FILE_PATH):
            self.save()
            return
        try:
            with open(self.FILE_PATH, "r") as f:
                data = json.load(f)
                self.from_dict(data)
        except Exception:
            self._set_defaults()
            self.save()
            
    def save(self):
        with open(self.FILE_PATH, "w") as f:
            json.dump(self.to_dict(), f, indent=4)
            