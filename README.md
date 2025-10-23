# README.md

````markdown
# US States Game 🇺🇸🐢

A Turtle-graphics geography quiz: type U.S. state names to label them on a blank map. Correct guesses are drawn at the state’s coordinates, and when you’re done (or type `Exit`), the script saves a `states_to_learn.csv` with any states you missed.

## How It Works

- Loads a background image of the U.S. map (`blank_states_img.gif`) into the Turtle screen.
- Reads `50_states.csv` with columns: `state,x,y` (pixel coordinates for labels).
- Prompts you for state names until you’ve found all 50 or you type `Exit`.
- Writes unlabeled states to `states_to_learn.csv` for study later.

## Requirements

- Python 3.8+
- Standard library `turtle` (bundled with CPython)
- `pandas`

Install dependencies:
```bash
pip install pandas
````

## Project Structure

```
US States Game/
├── main.py
├── 50_states.csv            # columns: state,x,y
├── blank_states_img.gif     # background outline map (GIF)
└── states_to_learn.csv      # generated after you quit
```

> Make sure `50_states.csv` and `blank_states_img.gif` sit in the same folder as `main.py`.

## Usage

```bash
python main.py
```

* Type state names (case-insensitive; they’re normalized with `.title()`).
* Labels appear at the right coordinates when you’re correct.
* Type `Exit` to stop early and generate `states_to_learn.csv`.

## Notes & Tips

* If the window doesn’t appear on macOS, ensure you’re using a Python build with Tkinter (the official python.org installer includes it).
* Coordinates in `50_states.csv` are screen-pixel positions tuned for the provided GIF. If you change the image or window size, you’ll need updated coordinates.

## Possible Improvements

* Add input validation/autocomplete.
* Track time and streaks; show a final score panel.
* Persist progress between sessions.
* Support other countries/regions by swapping the image + CSV.

```

