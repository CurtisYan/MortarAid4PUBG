# Build and development

[Back to the README](../README.en.md) · [中文](development.md)

## Windows builds

Install the dependencies from `requirements.txt` and PyInstaller. Run the commands from the repository root. The default release is a single EXE.

```bash
python.exe -m PyInstaller --clean --noconfirm --onefile --windowed --uac-admin --name MortarAid --icon img\icon.ico --add-data "img;img" main.py
```

For an onedir build, use the spec file and compress the output directory.

```bash
python.exe -m PyInstaller --clean --noconfirm MortarAid.spec
```

```powershell
Compress-Archive -Path .\dist\MortarAid\* -DestinationPath .\dist\MortarAid-win64.zip -Force
```

## Developer workflow

### 0) Structure

- main.py: app composition layer, page switching, workflow orchestration, event wiring.
- mortar_tools/calculator.py: distance, elevation, and final mortar range calculation.
- mortar_tools/hotkey_state.py: Alt/Q state machine (start/exit anti-misfire logic).
- mortar_tools/settings_store.py: settings read/write and path resolution.
- mortar_tools/i18n_texts.py: centralized Chinese/English UI strings.

### 1) Start Flow (Alt + Q)

- Record Alt/Q press timestamps.
- Start only when interval <= start_combo_max_interval.
- Supports either Alt-first or Q-first.

### 2) Exit During Flow (Alt + Q)

- First 1.5s after start is anti-misfire window.
- Inside this window:
  - one Alt+Q: exit after window ends.
  - multiple Alt+Q: treated as misfire, no exit.
- After 1.5s, Alt+Q exits immediately.

### 3) Reset During Flow (Alt + Right)

- Sets reset_requested = True.
- Current step stops and restarts from scale step 1.

### 4) Mark Points (Alt + Left)

- Records mouse coordinates.
- Collects scale points, distance points, and elevation point.

### 5) Quick Adjust in Result Window (Alt + R)

- The result is visible for `result_hold_seconds` (1–60 seconds, default 5).
- Press `Alt + R` while the result is visible to auto-scroll.
- Auto-scroll resets to 700 first, then scrolls to target scale.

### 6) Settings Persistence

- The main window switches between Home, Settings, and Help.
- Settings controls the language, Alt + Q trigger window, and Alt + R result window.
- On Windows, saved to %APPDATA%/MortarAid/settings.json.
- Falls back to legacy root settings.json if needed.
