import errno
import json
import os
import sys
import tempfile
import time
from contextlib import suppress
from dataclasses import dataclass
from typing import Iterable


RESULT_HOLD_SECONDS_OPTIONS = (5, 8, 10, 15)


@dataclass
class AppSettings:
    language: str = "en"
    start_combo_max_interval: float = 0.5
    result_hold_seconds: int = 5
    adjust_hotkey: str = "r"


def _resolve_legacy_settings_path() -> str:
    if getattr(sys, "frozen", False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "settings.json")


def resolve_settings_path() -> str:
    """Return the settings file path in AppData on Windows, else legacy path."""
    if sys.platform == "win32":
        appdata_dir = os.getenv("APPDATA") or os.getenv("LOCALAPPDATA")
        if appdata_dir:
            return os.path.join(appdata_dir, "MortarAid", "settings.json")
    return _resolve_legacy_settings_path()


def _read_settings_data(path: str) -> dict:
    candidate_paths = [path]
    legacy_path = _resolve_legacy_settings_path()
    if legacy_path not in candidate_paths:
        candidate_paths.append(legacy_path)

    for candidate in candidate_paths:
        try:
            with open(candidate, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            continue
        except (json.JSONDecodeError, UnicodeDecodeError):
            return {}
        return data if isinstance(data, dict) else {}
    return {}


def load_settings(path: str, allowed_intervals: Iterable[float]) -> AppSettings:
    settings = AppSettings()
    try:
        data = _read_settings_data(path)
    except OSError:
        return settings

    lang = data.get("language")
    if isinstance(lang, str):
        settings.language = lang

    interval = data.get("start_combo_max_interval")
    if isinstance(interval, (int, float)):
        for option in allowed_intervals:
            if abs(float(interval) - float(option)) < 1e-6:
                settings.start_combo_max_interval = float(option)
                break

    seconds = data.get("result_hold_seconds")
    if type(seconds) is int and seconds in RESULT_HOLD_SECONDS_OPTIONS:
        settings.result_hold_seconds = seconds

    hotkey = data.get("adjust_hotkey")
    if hotkey in ("r", "alt+r"):
        settings.adjust_hotkey = hotkey

    return settings


def _lock_settings_file(file_descriptor: int) -> None:
    if sys.platform == "win32":
        import msvcrt

        deadline = time.monotonic() + 1
        while True:
            try:
                msvcrt.locking(file_descriptor, msvcrt.LK_NBLCK, 1)
                return
            except OSError as error:
                if error.errno not in (errno.EACCES, errno.EAGAIN) or time.monotonic() >= deadline:
                    raise
                time.sleep(0.02)
    else:
        import fcntl

        fcntl.flock(file_descriptor, fcntl.LOCK_EX)


def save_settings(path: str, **changes) -> None:
    path = os.path.abspath(path)
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    # Keep the lock on a separate file so replacing the settings file does not release it.
    with open(path + ".lock", "a+b") as lock_file:
        lock_file.seek(0)
        _lock_settings_file(lock_file.fileno())
        data = _read_settings_data(path)
        data.update(changes)
        _write_settings_data(path, directory, data)


def _write_settings_data(path: str, directory: str, data: dict) -> None:
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=directory, prefix=".settings-", suffix=".tmp", delete=False
        ) as f:
            temp_path = f.name
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(temp_path, path)
        temp_path = None
    finally:
        if temp_path is not None:
            with suppress(OSError):
                os.unlink(temp_path)
