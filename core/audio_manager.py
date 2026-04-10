import pygame

class AudioManager:
    def __init__(self):
        self.settings = None
        
        self.master = 1.0
        self.music = 1.0
        self.sfx = 1.0
        self.ui = 1.0
        
        self.muted = False
        self._last_music_volume = None
    
    def bind(self, settings):
        self.settings = settings
        
    def apply_settings(self):
        self.master = self.settings.master
        self.music = self.settings.music
        self.sfx = self.settings.sfx
        self.ui = self.settings.ui
        self.muted = self.settings.muted
        
        volume = 0 if self.muted else self.master
        pygame.mixer_music.set_volume(volume * self.music)
    
    def play_music(self, path, loop=True):
        pygame.mixer_music.load(path)
        pygame.mixer_music.play(-1 if loop else 0)
    
        self._apply_music_volume(force=True)
        
    def stop_music(self):
        pygame.mixer_music.stop()
        
    def _apply_music_volume(self, force=False):
        volume = 0 if self.muted else self.master * self.music
        if force or volume != self._last_music_volume:
            pygame.mixer_music.set_volume(volume)
            self._last_music_volume = volume
            
    def update(self):
        self._apply_music_volume()
        
    def play_sfx(self, sound):
        volume = 0 if self.muted else self.master * self.sfx
        sound.set_volume(volume)
        sound.play()
        
    def play_ui(self, sound):
        volume = 0 if self.muted else self.master * self.ui
        sound.set_volume(volume)
        sound.play()
        
    def set_master(self, value):
        self.master = max(0.0, min(1.0, value))
        
    def set_music(self, value):
        self.music = max(0.0, min(1.0, value))
    
    def set_sfx(self, value):
        self.sfx = max(0.0, min(1.0, value))
    
    def set_ui(self, value):
        self.ui = max(0.0, min(1.0, value))
        
    def toggle_mute(self):
        self.muted = not self.muted
        self._apply_music_volume(force=True)