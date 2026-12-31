"""Haunter Companion: a standalone Android UI/animation sandbox.

This app does not modify, inject into, or communicate with Among Us.
"""

from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.slider import Slider
from kivy.uix.switch import Switch
from kivy.uix.widget import Widget

BG = (0.035, 0.045, 0.075, 1)
PANEL = (0.075, 0.09, 0.14, 1)
PANEL_2 = (0.10, 0.12, 0.18, 1)
ACCENT = (0.55, 0.35, 0.95, 1)
TEXT = (0.92, 0.94, 1, 1)
MUTED = (0.60, 0.65, 0.76, 1)


class StyledButton(Button):
    def __init__(self, **kwargs):
        kwargs.setdefault("background_normal", "")
        kwargs.setdefault("background_down", "")
        kwargs.setdefault("background_color", ACCENT)
        kwargs.setdefault("color", TEXT)
        kwargs.setdefault("font_size", "14sp")
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(46))
        super().__init__(**kwargs)


class SectionLabel(Label):
    def __init__(self, **kwargs):
        kwargs.setdefault("color", TEXT)
        kwargs.setdefault("font_size", "16sp")
        kwargs.setdefault("bold", True)
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(34))
        kwargs.setdefault("halign", "left")
        kwargs.setdefault("valign", "middle")
        super().__init__(**kwargs)
        self.bind(size=self._align_text)

    def _align_text(self, *_):
        self.text_size = (self.width, None)


class InfoLabel(Label):
    def __init__(self, **kwargs):
        kwargs.setdefault("color", MUTED)
        kwargs.setdefault("font_size", "12sp")
        kwargs.setdefault("halign", "left")
        kwargs.setdefault("valign", "top")
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(48))
        super().__init__(**kwargs)
        self.bind(size=self._align_text)

    def _align_text(self, *_):
        self.text_size = (self.width, None)


class ToggleRow(BoxLayout):
    def __init__(self, label, callback=None, active=False, **kwargs):
        super().__init__(orientation="horizontal", size_hint_y=None,
                         height=dp(48), spacing=dp(8), **kwargs)
        self.add_widget(Label(text=label, color=TEXT, halign="left"))
        switch = Switch(active=active, size_hint=(None, None), size=(dp(54), dp(32)))
        if callback:
            switch.bind(active=lambda _switch, value: callback(value))
        self.add_widget(switch)


class SandboxMap(Widget):
    """A tiny local movement demo; it has no connection to Among Us."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_x = 0.5
        self.player_y = 0.5
        self.boundaries_enabled = True
        self.bind(pos=self.redraw, size=self.redraw)
        self.redraw()

    def redraw(self, *_):
        self.canvas.clear()
        with self.canvas:
            Color(*PANEL_2)
            Rectangle(pos=self.pos, size=self.size)
            Color(*MUTED)
            inset = dp(22)
            Line(rectangle=(self.x + inset, self.y + inset,
                            max(1, self.width - 2 * inset),
                            max(1, self.height - 2 * inset)), width=1.2)
            px = self.x + self.width * self.player_x
            py = self.y + self.height * self.player_y
            Color(*ACCENT)
            Ellipse(pos=(px - dp(10), py - dp(10)), size=(dp(20), dp(20)))

    def move(self, dx, dy):
        nx = self.player_x + dx
        ny = self.player_y + dy
        if self.boundaries_enabled:
            nx = min(0.88, max(0.12, nx))
            ny = min(0.88, max(0.12, ny))
        else:
            # Keep the marker visible while demonstrating boundary handling.
            nx = min(1.08, max(-0.08, nx))
            ny = min(1.08, max(-0.08, ny))
        self.player_x, self.player_y = nx, ny
        self.redraw()


class BaseScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))
        with root.canvas.before:
            Color(*BG)
            self._bg = Rectangle(pos=root.pos, size=root.size)
        root.bind(pos=self._update_bg, size=self._update_bg)
        header = BoxLayout(size_hint_y=None, height=dp(56), spacing=dp(8))
        header.add_widget(Label(text="HAUNTER", color=TEXT, bold=True,
                                font_size="20sp", halign="left"))
        header.add_widget(Label(text="COMPANION", color=ACCENT, bold=True,
                                font_size="11sp", halign="right"))
        root.add_widget(header)
        self.content = BoxLayout(orientation="vertical", spacing=dp(10))
        root.add_widget(self.content)
        self.add_widget(root)

    def _update_bg(self, instance, *_):
        self._bg.pos = instance.pos
        self._bg.size = instance.size


class MovementScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.content.add_widget(SectionLabel(text="Movement sandbox"))
        self.content.add_widget(InfoLabel(
            text="Standalone demo only. Move the marker around this sample room; it does not affect Among Us."))
        self.map = SandboxMap(size_hint_y=0.52)
        self.content.add_widget(self.map)
        self.boundary_text = Label(text="Room boundaries: ON", color=TEXT,
                                   size_hint_y=None, height=dp(28))
        self.content.add_widget(self.boundary_text)
        row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        toggle = StyledButton(text="Toggle boundary demo", background_color=PANEL_2)
        toggle.bind(on_release=self.toggle_boundaries)
        reset = StyledButton(text="Reset marker", background_color=PANEL_2)
        reset.bind(on_release=self.reset_marker)
        row.add_widget(toggle)
        row.add_widget(reset)
        self.content.add_widget(row)
        pad = GridLayout(cols=3, rows=2, spacing=dp(6), size_hint_y=None, height=dp(104))
        for text, delta in [("", (0, 0)), ("▲", (0, .06)), ("", (0, 0)),
                            ("◀", (-.06, 0)), ("▼", (0, -.06)), ("▶", (.06, 0))]:
            button = StyledButton(text=text or "·", background_color=PANEL_2)
            button.bind(on_release=lambda _btn, d=delta: self.map.move(*d))
            pad.add_widget(button)
        self.content.add_widget(pad)

    def toggle_boundaries(self, *_):
        self.map.boundaries_enabled = not self.map.boundaries_enabled
        state = "ON" if self.map.boundaries_enabled else "OFF (demo)"
        self.boundary_text.text = f"Room boundaries: {state}"

    def reset_marker(self, *_):
        self.map.player_x = self.map.player_y = 0.5
        self.map.redraw()


class VisualsScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.content.add_widget(SectionLabel(text="Animation previews"))
        self.content.add_widget(InfoLabel(
            text="These are previews inside this companion app, not animations injected into a live match."))
        self.preview = Label(text="👻\nIdle preview", color=TEXT, font_size="30sp")
        self.content.add_widget(self.preview)
        moon = StyledButton(text="Preview moonwalk-style animation")
        moon.bind(on_release=lambda *_: self.animate_preview("Moonwalk-style preview"))
        scan = StyledButton(text="Preview fake scan animation")
        scan.bind(on_release=lambda *_: self.animate_preview("Fake scan preview"))
        idle = StyledButton(text="Reset preview", background_color=PANEL_2)
        idle.bind(on_release=lambda *_: self.animate_preview("Idle preview"))
        self.content.add_widget(moon)
        self.content.add_widget(scan)
        self.content.add_widget(idle)

    def animate_preview(self, label):
        self.preview.text = f"👻\n{label}"


class ToolsScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.content.add_widget(SectionLabel(text="Client-side utilities"))
        self.content.add_widget(InfoLabel(
            text="This app is standalone. It cannot read Among Us memory, change game files, fix game rendering, or prevent server disconnects."))
        self.content.add_widget(SectionLabel(text="Black-screen troubleshooting"))
        self.content.add_widget(InfoLabel(
            text="Try switching away from the game and back, checking for an official update, and restarting the game. If it keeps happening, report it with your device and game version."))
        self.content.add_widget(SectionLabel(text="Build information"))
        self.content.add_widget(InfoLabel(
            text="Built with Python + Kivy. Push this project to GitHub and run the Android APK workflow to create a debug APK artifact."))


class HaunterCompanionApp(App):
    def build(self):
        self.title = "Haunter Companion"
        manager = ScreenManager()
        manager.add_widget(MovementScreen(name="movement"))
        manager.add_widget(VisualsScreen(name="visuals"))
        manager.add_widget(ToolsScreen(name="tools"))

        root = BoxLayout(orientation="vertical", spacing=dp(6))
        root.add_widget(manager)
        nav = BoxLayout(size_hint_y=None, height=dp(54), padding=(dp(10), dp(4)), spacing=dp(6))
        for label, screen_name in [("Movement", "movement"), ("Visuals", "visuals"), ("Tools", "tools")]:
            button = StyledButton(text=label, background_color=PANEL_2)
            button.bind(on_release=lambda _btn, target=screen_name: setattr(manager, "current", target))
            nav.add_widget(button)
        root.add_widget(nav)
        return root


if __name__ == "__main__":
    HaunterCompanionApp().run()
