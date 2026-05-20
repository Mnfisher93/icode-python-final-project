# Baseball Scout Agent

## What You Are Building

You are building an AI-style scouting agent that reads baseball statistics, ranks
players using an algorithm YOU design, picks the best player, and explains its
reasoning with a chart. By the end of this project you will have a working pipeline
that touches every major skill from Green Belt: scraping, data science, algorithms,
object-oriented programming, and a taste of machine-learning-style decision making.

## The Pipeline

```
SCRAPE  ->  STORE  ->  RANK  ->  DECIDE  ->  REPORT
```

| Stage   | What happens                                                        |
|---------|---------------------------------------------------------------------|
| SCRAPE  | Read player stats from an HTML file using BeautifulSoup.            |
| STORE   | Convert the raw data into a pandas DataFrame.                       |
| RANK    | Score and sort players with YOUR OWN algorithm and sort function.   |
| DECIDE  | Pick one player and write a one-sentence scouting reason.           |
| REPORT  | Print a clean report to the console and save a bar chart as a PNG.  |

## Setup

1. **Clone or download** this repository to your computer.

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS / Linux
   venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the agent**:
   ```bash
   python main.py
   ```
   The first time you run it you will see `NotImplementedError` messages.
   That is expected -- your job is to fill in the TODO blocks so the agent works.

## Milestone Checklist

Work through these in order. Each one builds on the last.

- [ ] **Milestone 1 -- Scrape**: Get `scrape()` returning a list of player dictionaries.
- [ ] **Milestone 2 -- DataFrame**: Confirm `to_dataframe()` turns your list into a clean DataFrame.
- [ ] **Milestone 3 -- Rank**: Write your own scoring formula AND your own sort in `rank()`.
- [ ] **Milestone 4 -- Chart**: Verify that `chart()` saves a bar chart of your top 5 players.
- [ ] **Milestone 5 -- Decide**: Write `decide()` to pick one player and explain why.
- [ ] **Milestone 6 -- Stretch Goals**: Try inheritance, live scraping, or an LLM blurb.

## Rubric -- How This Maps to Green Belt Sprints

| Project Part                              | Green Belt Sprint              |
|-------------------------------------------|--------------------------------|
| Scraping HTML + building the DataFrame    | Sprint 4 (Data Science)        |
| Your own sort/search inside `rank()`      | Sprint 3 (Algorithms)          |
| The `ScoutAgent` class                    | Sprint 5 (OOP)                 |
| The `decide()` / prediction step          | Sprint 6 (ML / Intelligence)   |

## Stretch Goals (Optional)

- Add a second scout subclass for pitchers to see inheritance and polymorphism
  in action. See `stretch_inheritance.py` for a guided example.
- Swap the local HTML file for a live stats URL once your offline version works.
- Feed the ranked table to an LLM and have it write the scouting blurb in plain English.

## Project Structure

```
green-belt-final/
  main.py                  # Entry point -- run this
  scout_agent.py           # The ScoutAgent class (YOUR work goes here)
  stretch_inheritance.py   # Optional OOP stretch goal
  requirements.txt         # Python dependencies
  data/
    players.html           # Bundled offline stats page
```

Good luck, scout. Go find your franchise player.
