import pygame
from core.state import State
from ui.ui_manager import UIManager
from ui.button import Button
from ui.panel import Panel
from ui.label import Label
from ui.tab_container import TabContainer
from ui.check_box import CheckBox
from ui.container import Container
from ui.select_box import SelectBox
from ui.slider import Slider
from ui.footer import Footer

class OptionsState(State):
    def __init__(self, ctx):
        self.ctx = ctx
        
        font = pygame.font.SysFont("Arial", 20)
        
        self.ui = UIManager()
        
        self.tabs = TabContainer(
            pos=(0.5, 0.5),
            size=(500, 320),
            font=font,
            anchor="center"
        )
        
        general_panel = self.create_general_panel(font)
        video_panel = self.create_video_panel(font)
        sound_panel = self.create_sound_panel(font)
        controls_panel = Panel((0,0), (500, 280))
                
        self.tabs.add_tab("General", general_panel)
        self.tabs.add_tab("Video", video_panel)
        self.tabs.add_tab("Sound", sound_panel)
        self.tabs.add_tab("Controls", controls_panel)
        
        self.ui.add(self.tabs)
        
        self.footer = Footer(
            pos=(0.5, 0.90),
            size=(520, 40),
            font=font,
            on_back=self.back,
            on_apply=self.apply_settings,
            on_reset=self.reset_settings,
            anchor="center"
        )
        self.ui.add(self.footer)
        
    def create_general_panel(self, font):
        panel = Panel(
            pos=(0, 0),
            size=(500, 280),
            layout="vertical",
            spacing=15,
            padding=10,
            aling="center"
        )
        
        row_diff = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_diff = Label("Difficulty", font)
        select_diff = SelectBox(
            (0, 0),
            (150, 30),
            ["Easy", "Normal", "Hard"],
            font
        )            
        row_diff.add(label_diff)
        row_diff.add(select_diff)
        
        row_lang = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_lang = Label("Language", font)
        select_lang = SelectBox(
            (0, 0),
            (150, 30),
            ["English", "Español"],
            font
        )
        row_lang.add(label_lang)
        row_lang.add(select_lang)
        
        row_tip = Container((0, 0), (380, 30), layout="horizontal", spacing=10, aling="space_between")
        label_tip = Label("Show Tooltips", font)
        checkbox_tip = CheckBox((0, 0))
        row_tip.add(label_tip)
        row_tip.add(checkbox_tip)
        
        row_save = Container((0, 0), (380, 30), layout="horizontal", spacing=10, aling="space_between")
        label_save = Label("Show Auto-Save", font)
        checkbox_save = CheckBox((0, 0))
        row_save.add(label_save)
        row_save.add(checkbox_save)
        
        panel.add(row_diff)
        panel.add(row_lang)
        panel.add(row_tip)
        panel.add(row_save)
        
        return panel
    
    def create_video_panel(self, font):
        panel = Panel(
            pos=(0, 0),
            size=(500, 280),
            layout="vertical",
            spacing=15,
            padding=10,
            aling="center"
        )
        def on_fullscreen_toggle():
            renderer = self.ctx.get("renderer")
            if renderer.fullscreen:
                renderer.set_display_mode("fullscreen")
            else:
                renderer.set_display_mode("windowed", (1280, 720))
            
        def on_resolution_change(value):
            renderer = self.ctx.get("renderer")
            if renderer.mode == "fullscreen":
                return
            resolutions = {
                "640x360": (640, 360),
                "1280x720": (1280, 720),
                "1920x1080": (1920, 1080)
            }
            if value in resolutions:
                renderer.set_display_mode("windowed", resolutions[value])
            
        row_res = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_res = Label("Resolution", font)
        select_res = SelectBox(
            (0, 0),
            (160, 30),
            ["640x360", "1280x720", "1920x1080"],
            font,
            on_change=on_resolution_change
        )
        row_res.add(label_res)
        row_res.add(select_res)
        
        row_full = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_full = Label("Fullscreen", font)
        checkbox_full = CheckBox((0, 0), on_change=on_fullscreen_toggle)
        
        row_full.add(label_full)
        row_full.add(checkbox_full)
        
        panel.add(row_res)
        panel.add(row_full)
        
        return panel
    
    def create_sound_panel(self, font):
        
        audio = self.ctx.get("audio")
        
        def toggle_mute():
            audio = self.ctx.get("audio")
            audio.toggle_mute()
        
        panel = Panel(
            pos=(0, 0),
            size=(500, 280),
            layout="vertical",
            spacing=15,
            padding=10,
            aling="center"
        )
        
        row_master = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_master = Label("Master Volume", font)
        slider_master = Slider(
            (0, 0),
            (160, 10),
            value=audio.master,
            on_change=audio.set_master
        )
        row_master.add(label_master)
        row_master.add(slider_master)
        
        row_music = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_music = Label("Music Volume", font)
        slider_music = Slider(
            (0, 0),
            (160, 10),
            value=audio.music,
            on_change=audio.set_music
        )
        row_music.add(label_music)
        row_music.add(slider_music)
        
        row_sfx = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_sfx = Label("SFX Volume", font)
        slider_sfx = Slider(
            (0, 0),
            (160, 10),
            value=audio.sfx,
            on_change=audio.set_sfx
        )
        row_sfx.add(label_sfx)
        row_sfx.add(slider_sfx)
        
        row_ui = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_ui = Label("UI Volume", font)
        slider_ui = Slider(
            (0, 0),
            (160, 10),
            value=audio.ui,
            on_change=audio.set_ui
        )
        row_ui.add(label_ui)
        row_ui.add(slider_ui)
        
        row_mute = Container((0, 0), (380, 40), layout="horizontal", spacing=10, aling="space_between")
        label_mute = Label("Mute All", font)
        checkbox_mute = CheckBox(
            (0, 0),
            on_change=toggle_mute()    
        )
        
        row_mute.add(label_mute)
        row_mute.add(checkbox_mute)
        
        panel.add(row_master)
        panel.add(row_music)
        panel.add(row_sfx)
        panel.add(row_ui)
        panel.add(row_mute)
        
        self.slider_master = slider_master
        self.slider_music = slider_music
        self.slider_sfx = slider_sfx
        self.slider_ui = slider_ui
        self.checkbox_mute = checkbox_mute
        
        return panel
                
    def apply_settings(self):
        audio = self.ctx.get("audio")
        s = self.ctx.get("settings")
        
        s.master = self.slider_master.value
        s.music = self.slider_music.value
        s.sfx = self.slider_sfx.value
        s.ui = self.slider_ui.value
        s.muted = self.checkbox_mute.checked
        
        audio.set_master(s.master)
        audio.set_music(s.music)
        audio.set_sfx(s.sfx)
        audio.set_ui(s.ui)

        if s.muted != audio.muted:
            audio.toggle_mute()
            
        s.save()
            
    def reset_settings(self):
        settings = self.ctx.get("settings")
        settings._set_defaults()
        self.sync_ui_with_settings()
        
    def sync_ui_with_settings(self):
        s = self.ctx.get("settings")
        
        self.slider_master.set_value(s.master)
        self.slider_music.set_value(s.music)
        self.slider_sfx.set_value(s.sfx)
        self.slider_ui.set_value(s.ui)
        
        self.checkbox_mute.checked = s.muted
                   
    def general(self):
        print("General settings")
    
    def video(self):
        print("Video settings")
        
    def sound(self):
        print("Sound settings")
        
    def controls(self):
        print("Controls settings")
        
    def back(self):
        state = self.ctx.get("state")
        state.set_state("menu")
    
    # def handle_events(self, events):
    #     self.ui.handle_events(events)
    
    def on_enter(self):
        self.sync_ui_with_settings()
        audio = self.ctx.get("audio")
        audio.play_music("resources/menu.mp3")
    
    def on_exit(self):
        print("Exit Options")
        
    def update(self):  
        self.ui.update(self.ctx)
         
    def draw(self): 
        renderer = self.ctx.get("renderer")
        surface = renderer.get_surface()
        surface.fill((0, 0, 255))
        self.ui.draw(surface)