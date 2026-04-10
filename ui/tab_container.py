import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors
from ui.tab_bar import TabBar
from ui.panel import Panel
from ui.tab_button import TabButton
from ui.tab import Tab
from ui.footer import Footer

class TabContainer(UIElement):
    def __init__(self, pos, size, font, anchor="topleft"):
        super().__init__(pos, anchor)
        
        self.size = size
        self.rect = pygame.Rect(0, 0, size[0], size[1])
        self.font = font
        
        self.tabs = []
        self.current_tab = None
        
        self.root_panel = Panel(
            pos=pos,
            size=size,
            anchor=anchor,
            layout="vertical",
            spacing=0,
            padding=0
        )
        
        self.tab_bar = Panel(
            pos=(0, 0),
            size=(size[0], 40),
            layout="horizontal",
            spacing=10,
            padding=10,
            aling="space_around"
        )

        self.content_panel = Panel(
            pos=(0, 0),
            size=(size[0], size[1] - 40),
            layout="vertical",
            spacing=0,
            padding=0,
            anchor="center"
            )
         
        self.root_panel.add(self.tab_bar)
        self.root_panel.add(self.content_panel)
        
    def add_tab(self, name, panel):
        
        def on_click():
            self.set_active_tab(tab)
            
        button = TabButton(
            pos=(0, 0),
            size=(110, 30),
            text=name,
            font=self.font,
            on_click=on_click
        )
        
        tab = Tab(name, panel, button)
        
        self.tab_bar.add(button)
    
        self.tabs.append(tab)
        
        if self.current_tab is None:
            self.set_active_tab(tab)
            
    def set_active_tab(self, tab):
        self.current_tab = tab
        
        for t in self.tabs:
            t.button.active = (t == tab)
        
        self.content_panel.children.clear()
        
        self.content_panel.add(tab.panel)
        
    def update(self, ctx):
        self.root_panel.update(ctx)
        
    def draw(self, surface):
        self.root_panel.draw(surface)
        pass
        