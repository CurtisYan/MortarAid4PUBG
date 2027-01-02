# Mortar Aid For PUBG

A PUBG mortar ranging tool that uses the map scale and corrects for in-game elevation differences. For technical discussion and entertainment.

[Download 1 (Lanzou, password: 1234)](https://curtisyan.lanzouu.com/b00wo9rdmj) · [Download 2 (GitHub Releases)](https://github.com/CurtisYan/MortarAid4PUBG/releases/latest)

[Ranging theory and references](docs/theory.en.md) · [Build and development](docs/development.en.md) · [中文](README.md)

## Shortcuts

| Shortcut | Action |
| --- | --- |
| `Alt + Q` | Start or exit measurement |
| `Alt + left mouse button` | Mark a point |
| `Alt + right mouse button` | Restart marking |
| `R / Alt + R` | Automatically set the in-game mortar scale while the result is visible |

Open **Settings** to change the language, the Alt + Q trigger window (0.3, 0.5, or 0.8 seconds), or the R / Alt + R result window (5, 8, 10, or 15 seconds, default 5). The last setting controls both how long the result stays visible and how long R / Alt + R is available. Changes are saved automatically.

If the shortcuts fail to register, try right-clicking the app icon and choosing **Run as administrator**.

## Measure in three steps

1. Open the game map and press `Alt + Q`. Mark two endpoints of a 100 m grid interval to calibrate the scale. Keep the map at the same zoom through step 2.

   ![Marking the map scale](img/guide-step1.png)

2. Mark your position and the target position on the map.
3. Mount the mortar in the game and press `Tab` or `Esc` to show the cursor. Mark the target icon on screen. When the result appears, press `R / Alt + R` to apply it.

   ![Marking the in-game target icon](img/guide-step2.png)

Choose R or Alt + R in Settings. The first-run default is R. Close the map or inventory before adjusting. The tool resets to 700 m, then interpolates the scale table using whole and fractional wheel steps.

Only the fifth point's vertical coordinate is used to estimate elevation. This assumes a level screen center and the calibrated field of view. Camera pitch affects the estimate.
