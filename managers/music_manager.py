"""Manages background music"""
from pathlib import Path
from PyQt6.QtCore import QUrl
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput


class MusicManager:
    """Controls background music and volume"""
    def __init__(self) -> None:
        project_folder = Path(__file__).resolve().parent.parent
        music_path = project_folder / "assets" / "music" / "cozyinn_theme.wav"

        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()

        self.player.setAudioOutput(self.audio_output)
        self.player.setSource(QUrl.fromLocalFile(str(music_path)))

        self.player.setLoops(QMediaPlayer.Loops.Infinite)
        self.audio_output.setVolume(0.5)

    def play_music(self) -> None:
"""Plays the music"""
        self.player.play()

    def stop_music(self) -> None:
"""Stops the music"""
        self.player.stop()

    def set_volume(self, volume: int) -> None:
"""Sets the music volume out of 100"""
        self.audio_output.setVolume(volume / 100)

    def toggle_mute(self, muted: bool) -> None:
"""Toggles the mute functionality"""
        self.audio_output.setMuted(muted)
