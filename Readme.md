# Mystery Escape Game

A simple text-based adventure game written in Python. You wake up inside a locked room and must explore it, find a key, and use it to escape.

## Features

- Explore a mysterious locked room through text-based choices.
- Check whether the door is locked.
- Search under the table to find the key.
- Inspect the window.
- Request hints when you need help.
- Track how many hints you have used.
- **Score System:** Earn points by finding the key and escaping.
- Lose 10 points each time you receive a new hint.
- Earn 50 points for finding the key.
- Earn 100 bonus points for escaping successfully.
- Check your current score during the game.
- View your final score after completing the game.

## What's New in Version 1.1.0

- Added a new Score System.
- Added a score display during gameplay.
- Added points and penalties for different actions.
- Added a final score summary after escaping.
- Improved input validation.

## Requirements

- Python 3

No external Python packages are required.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/parhamyosfi/mystery_escape_game.git
   ```

2. Open the project folder:

   ```bash
   cd mystery_escape_game
   ```

3. Run the game:

   ```bash
   python main.py
   ```

   On some Windows installations, you can use:

   ```bash
   py main.py
   ```

## How to Play

Choose an action by entering its number:

1. Check the door.
2. Look under the table.
3. Look at the window.
4. Get a hint.
5. Check your score.

Find the key under the table, then check the door to escape.

## Scoring System

| Action | Points |
|---|---:|
| Find the key | +50 |
| Use a new hint | -10 |
| Escape successfully | +100 |

Your final score is displayed when you complete the game.

## Screenshots

A real gameplay screenshot will be added here.

## Project Structure

```text
mystery_escape_game/
├── main.py
├── README.md
└── .gitignore
```

## Contributors

- [Parham Yousefi](https://github.com/parhamyosfi) — Project Creator