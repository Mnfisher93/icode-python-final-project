"""
scout_agent.py  --  The Baseball Scout Agent

This file defines the ScoutAgent class. It follows a five-step pipeline:

    SCRAPE  ->  STORE  ->  RANK  ->  DECIDE  ->  REPORT

Some methods are already written for you (marked "PROVIDED").
Your job is to complete every method that has a TODO(student) comment.
"""

from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Use a non-interactive backend so charts save without a window.
import matplotlib.pyplot as plt


class ScoutAgent:
    """
    A scouting agent that reads baseball stats, ranks players, picks the best
    one, and explains why -- all in Python.

    Think of this class as a robot scout: you give it a stats page and it does
    the analysis for you.
    """

    def __init__(self, data_path="data/players.html"):
        """
        PROVIDED -- Set up the agent with a path to the HTML stats file.

        We store the path so every other method knows where to find the data.
        We also create an empty variable for the DataFrame; it gets filled in
        later when run() calls to_dataframe().
        """
        self.data_path = data_path
        self.df = None  # Will hold the pandas DataFrame after scraping.

    # ------------------------------------------------------------------
    # STEP 1: SCRAPE
    # ------------------------------------------------------------------

    def scrape(self) -> list[dict]:
        """
        Read data/players.html with BeautifulSoup and return a list of
        player dictionaries.

        Each dict should look like:
            {"Player": "Marcus Vega", "Team": "NYM", "G": "154", ...}

        This is the SCRAPE step of the pipeline. We pull raw data out of an
        HTML table so the rest of the pipeline has something to work with.
        """

        # TODO(student): Complete this method.
        #
        # Steps to follow:
        #   1. Open self.data_path and read the HTML content.
        #   2. Create a BeautifulSoup object:
        #          soup = BeautifulSoup(html, "html.parser")
        #   3. Find the table with id="stats":
        #          table = soup.find("table", id="stats")
        #   4. Get the header row to learn the column names (th tags).
        #   5. Loop through every data row (tr tags inside tbody).
        #      For each row, grab every cell (td tags) with cell.text.strip().
        #   6. Build a dict mapping column names -> cell values and append it
        #      to a list.
        #   7. Return the list of dicts.
        #
        # OPTIONAL (later): Replace the local file with a live URL using
        # the requests library:
        #     import requests
        #     response = requests.get("https://example.com/stats")
        #     html = response.text

        raise NotImplementedError(
            "Build scrape() -- return a list of dicts, one per player."
        )

    # ------------------------------------------------------------------
    # STEP 2: STORE (convert to a DataFrame)
    # ------------------------------------------------------------------

    def to_dataframe(self, rows: list[dict]) -> pd.DataFrame:
        """
        PROVIDED -- Turn the list of player dicts into a pandas DataFrame
        and convert number columns from strings to actual numbers.

        Why do we need this? Raw scraped data is all strings ("38" instead
        of the number 38). Pandas needs real numbers so we can do math on
        them -- like computing averages or sorting by home runs.
        """
        df = pd.DataFrame(rows)

        # These columns should be integers.
        int_cols = ["G", "AB", "H", "HR", "RBI", "BB"]
        for col in int_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

        # These columns should be floats (decimals).
        float_cols = ["AVG", "OBP"]
        for col in float_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

        return df

    # ------------------------------------------------------------------
    # STEP 3: RANK
    # ------------------------------------------------------------------

    def rank(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Rank players from best to worst using YOUR OWN algorithm.

        This is the RANK step. You need to do two things:
          1. Invent a scoring formula (a "value" score for each player).
          2. Sort the DataFrame by that score using a sort YOU write yourself
             (bubble sort or selection sort from Sprint 3).

        Do NOT just call df.sort_values() -- that defeats the purpose of
        practicing your algorithm skills.

        Return the sorted DataFrame with a new column called "value".
        """

        # TODO(student): Complete this method.
        #
        # Part A -- Scoring:
        #   Come up with a formula that combines stats into one number.
        #   Example idea (feel free to change the weights):
        #       value = (OBP * 100) + (HR * 2) + (RBI * 1.5) - (AB - H) * 0.1
        #   Add your score as a new column:  df["value"] = ...
        #
        # Part B -- Sorting:
        #   Convert the DataFrame to a list of rows, sort that list with a
        #   bubble sort or selection sort you write yourself, then rebuild
        #   the DataFrame from the sorted list.
        #
        #   Pseudocode for selection sort:
        #       for i in range(len(rows)):
        #           max_idx = i
        #           for j in range(i + 1, len(rows)):
        #               if rows[j]["value"] > rows[max_idx]["value"]:
        #                   max_idx = j
        #           rows[i], rows[max_idx] = rows[max_idx], rows[i]
        #
        #   After sorting, rebuild with:
        #       df = pd.DataFrame(rows)
        #
        # Return the sorted DataFrame.

        raise NotImplementedError(
            "Write rank() -- add a 'value' column and sort with your own sort algorithm."
        )

    # ------------------------------------------------------------------
    # STEP 4: DECIDE
    # ------------------------------------------------------------------

    def decide(self, ranked_df: pd.DataFrame) -> dict:
        """
        Pick ONE player and explain why. This is the "intelligence" step.

        Return a dictionary with two keys:
            {
                "pick": "Player Name",
                "reason": "One sentence explaining your choice."
            }

        This is the DECIDE step -- the agent uses the ranked data to make
        a recommendation, like a real scout would.
        """

        # TODO(student): Complete this method.
        #
        # Basic approach:
        #   The top player in ranked_df is at index 0 (because rank() sorted
        #   it best-to-worst). Grab that row and build your return dict.
        #
        #   Example:
        #       top = ranked_df.iloc[0]
        #       return {
        #           "pick": top["Player"],
        #           "reason": f"Led all hitters with a value score of {top['value']:.1f}."
        #       }
        #
        # Stretch idea:
        #   Use numpy to predict next-season HR with a simple formula or
        #   linear trend.  Example:
        #       predicted_hr = int(np.round(top["HR"] * 1.05))
        #       Include the prediction in your reason string.

        raise NotImplementedError(
            "Write decide() -- return {'pick': name, 'reason': text}."
        )

    # ------------------------------------------------------------------
    # STEP 5a: CHART (provided)
    # ------------------------------------------------------------------

    def chart(self, ranked_df: pd.DataFrame, out: str = "top_players.png"):
        """
        PROVIDED -- Create a bar chart of the top 5 players by value score
        and save it as a PNG image.

        Charts make your scouting report look professional. This method
        takes the ranked DataFrame you built and visualizes the best players.
        """
        top5 = ranked_df.head(5)

        fig, ax = plt.subplots(figsize=(10, 6))
        colors = ["#1a3a5c", "#2e6b9e", "#4a90c4", "#7ab3d4", "#a8d0e6"]
        bars = ax.barh(top5["Player"], top5["value"], color=colors)

        ax.set_xlabel("Scout Value Score", fontsize=12)
        ax.set_title("Top 5 Players -- Scout Agent Report", fontsize=14, fontweight="bold")
        ax.invert_yaxis()  # Best player on top.

        # Add value labels on each bar.
        for bar, val in zip(bars, top5["value"]):
            ax.text(
                bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                f"{val:.1f}", va="center", fontsize=10
            )

        plt.tight_layout()
        plt.savefig(out, dpi=150)
        plt.close()
        print(f"[chart] Saved chart to {out}")

    # ------------------------------------------------------------------
    # STEP 5b: REPORT (provided)
    # ------------------------------------------------------------------

    def report(self, decision: dict):
        """
        PROVIDED -- Print a tidy scouting report to the console.

        This takes the decision dictionary from decide() and formats it
        so it reads like a real scouting memo.
        """
        print()
        print("=" * 50)
        print("  BASEBALL SCOUT AGENT -- FINAL REPORT")
        print("=" * 50)
        print(f"  The Pick : {decision['pick']}")
        print(f"  Reason   : {decision['reason']}")
        print("=" * 50)
        print()

    # ------------------------------------------------------------------
    # ORCHESTRATION (provided)
    # ------------------------------------------------------------------

    def run(self):
        """
        PROVIDED -- Run the full scouting pipeline in order.

        This is the method that ties everything together. It calls each
        step one at a time, passing data forward through the pipeline:

            scrape -> to_dataframe -> rank -> chart -> decide -> report
        """
        print("[scout] Starting the Baseball Scout Agent...")

        # Step 1: Scrape the HTML file into a list of dicts.
        print("[scout] Step 1/5 -- Scraping player data...")
        rows = self.scrape()
        print(f"[scout]   Found {len(rows)} players.")

        # Step 2: Convert to a pandas DataFrame.
        print("[scout] Step 2/5 -- Building DataFrame...")
        self.df = self.to_dataframe(rows)
        print(self.df.to_string(index=False))
        print()

        # Step 3: Rank players with your algorithm.
        print("[scout] Step 3/5 -- Ranking players...")
        ranked = self.rank(self.df)
        print("[scout]   Ranking complete.")

        # Step 4: Generate the chart.
        print("[scout] Step 4/5 -- Generating chart...")
        self.chart(ranked)

        # Step 5: Make a decision and print the report.
        print("[scout] Step 5/5 -- Making the pick...")
        decision = self.decide(ranked)
        self.report(decision)

        print("[scout] Done. Go win some games.")
