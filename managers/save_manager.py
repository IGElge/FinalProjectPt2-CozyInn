"""Handles saving and loading game progress."""
import csv
import json
from pathlib import Path
from models.game_state import GameState

class SaveManager:
    """Save and load game progress using a csv file"""
    def __init__(self) -> None:
        """Set the location of the save file so it can be used later"""
        project_folder = Path(__file__).resolve().parent.parent
        self.save_file = project_folder / "data" / "save_data.csv"

    def save_game(self, game_state: GameState) -> None:
        """Save game progress"""
        save_data = {
            "current_guest": game_state.current_guest,
            "guest_progress": game_state.guest_progress,
        }

        self.save_file.parent.mkdir(parents=True, exist_ok=True)

        with self.save_file.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["key", "value"])

            for key, value in save_data.items():
                writer.writerow([key, json.dumps(value)])

    def load_game(self) -> GameState:
        """Load saved progress or raise an error if the save is invalid"""
        if not self.save_file.is_file():
            raise FileNotFoundError("No save file was found. Please start a new game.")
        try:
            with self.save_file.open("r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                header = next(reader, None)

                if header != ["key", "value"]:
                    raise ValueError("Invalid save file format.")

                save_data = {}

                for row in reader:
                    if len(row) != 2:
                        raise ValueError("Invalid row in save file.")

                    if row[0] in save_data:
                        raise ValueError("Duplicate save data entry.")

                    save_data[row[0]] = json.loads(row[1])

            current_guest = save_data["current_guest"]
            guest_progress = save_data["guest_progress"]

            if not isinstance(current_guest, str):
                raise ValueError("Invalid current guest.")

            if not isinstance(guest_progress, dict):
                raise ValueError("Invalid guest progress.")

            if current_guest not in guest_progress:
                raise ValueError("Current guest progress is missing.")

            for progress in guest_progress.values():
                if not isinstance(progress, dict):
                    raise ValueError("Invalid guest progress entry.")

                if not isinstance(progress.get("current_node"), str):
                    raise ValueError("Invalid dialogue position.")

                if not isinstance(progress.get("discoveries"), list):
                    raise ValueError("Invalid discoveries.")

                for key in ("conversation_completed","postcard_unlocked","visited"):
                    if not isinstance(progress.get(key), bool):
                        raise ValueError(f"Invalid progress value: {key}.")

            game_state = GameState()
            game_state.guest_progress = guest_progress
            game_state.set_current_guest(current_guest)

            return game_state

        except FileNotFoundError:
            raise

        except (OSError, csv.Error, json.JSONDecodeError, ValueError, TypeError, KeyError, IndexError) as error:
            raise ValueError(f"Your save file is corrupted or invalid: {error}") from error