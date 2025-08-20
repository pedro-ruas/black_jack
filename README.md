## Python Blackjack: A Console Application
### Project Overview
This project is a console-based implementation of the classic card game, Blackjack, written in Python. Originally a personal project to learn the language, it has been refactored to follow modern Python best practices, including **Object-Oriented Programming (OOP)** and **modular design** with packages and modules. The game is designed for 1-7 human players to play against a computer-controlled dealer.

---

### Features
- Multi-Player Support: Play with up to 7 human players.

- Interactive Gameplay: The game guides you through a turn-based system with clear instructions for available moves.

- Dynamic Player Management: Start a new game with the same players and their chips, or a new set of players.

- Betting System: Players start with 100 chips and can place bets from 1 to 100 chips.

- Blackjack Rules: The game follows standard Blackjack rules, including busting, blackjack payouts, and comparing hands.

- Console-Based Interface: All gameplay, including player input and game results, is handled within the console for a simple and streamlined experience.

---

### Gameplay Flow
1. **Welcome & Story:** A brief introduction sets the stage for the game.

2. **Player Setup:** You'll be prompted to enter each player's name one at a time. Pressing enter on an empty name indicates you're done.

3. **Betting Phase:** Each player places a bet from their chip balance.

4. **Card Dealing:** Cards are dealt to all players and the dealer. Players' hands are shown, with one of the dealer's cards hidden.

5. **Player Turns:** Each player takes their turn, choosing from available moves like "Hit," "Stand," "Double Down," etc.

6. **Dealer's Turn:** Once all players have finished, the dealer reveals their hidden card and plays according to standard rules.

7. **Results & Payouts:** The winner of each round is determined, and chips are added to or removed from each player's balance.

8. **Scoreboard:** A summary of each player's current chip count is displayed.

9. **New Game Option:** The game asks if you want to play another round, with the option to keep the current players and their chips or start from scratch.

---

### Project Structure
This project has been restructured for better readability and maintainability. Key modules and their roles include:

- `blackjack.py`: The main entry point for the game.

- `models/`: The core game classes.

  - `player.py`: Defines the Player class and methods.
  - `black_jack.py`: Defines the game class
  - `card.py`: Defines Card class
  - `chips.py`: Defines Chips class
  - `hand.py`: Defines Hand class
  - `deck.py`: Defines Deck class
- `utils/`: Handles methods used by more than one class or not related to a specific class
- `data/` Defines fixed data, used for generating the cards

---

### How to Run the Game
1. Clone this repository

2. Navigate to the project directory in your terminal.

3. Run the main file:

```
python blackjack.py

  or

python3 blackjack.py
```