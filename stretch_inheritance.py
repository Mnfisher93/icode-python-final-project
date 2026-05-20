"""
stretch_inheritance.py  --  STRETCH GOAL (you do not need this to finish)

This file shows how you could redesign the project using INHERITANCE.
Inheritance lets you write a base class once and then create specialized
versions (subclasses) that share the same pipeline but change specific steps.

This is NOT imported by main.py. It is a standalone teaching example.
Read it, try running it, and see how polymorphism works in practice.

Key vocabulary:
  - Base class: The general blueprint (Agent).
  - Subclass: A specialized version that inherits from the base (ScoutAgent, PitcherScout).
  - Override: When a subclass replaces a method from the base class.
  - Polymorphism: Calling the same method name on different objects and getting
    different behavior because each subclass has its own version.
"""

from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ---------------------------------------------------------------------------
# BASE CLASS -- The general "Agent" blueprint
# ---------------------------------------------------------------------------

class Agent:
    """
    A generic scouting agent. It knows the pipeline (run method) but does
    not know HOW to scrape, rank, or decide -- subclasses fill those in.

    This is like a job description: it says what steps to follow, but each
    scout does them in their own way.
    """

    def __init__(self, data_path="data/players.html"):
        self.data_path = data_path
        self.df = None

    def scrape(self) -> list[dict]:
        """Subclasses must override this to pull data from the HTML."""
        raise NotImplementedError("Subclass must implement scrape().")

    def to_dataframe(self, rows: list[dict]) -> pd.DataFrame:
        """Convert rows to a DataFrame. Shared by all agents."""
        df = pd.DataFrame(rows)
        for col in df.columns:
            if col not in ("Player", "Team"):
                df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
        return df

    def rank(self, df: pd.DataFrame) -> pd.DataFrame:
        """Subclasses must override this to rank players."""
        raise NotImplementedError("Subclass must implement rank().")

    def decide(self, ranked_df: pd.DataFrame) -> dict:
        """Subclasses must override this to pick a player."""
        raise NotImplementedError("Subclass must implement decide().")

    def report(self, decision: dict):
        """Print the scouting report. Shared by all agents."""
        print()
        print("=" * 50)
        print(f"  {self.__class__.__name__} -- FINAL REPORT")
        print("=" * 50)
        print(f"  The Pick : {decision['pick']}")
        print(f"  Reason   : {decision['reason']}")
        print("=" * 50)
        print()

    def run(self):
        """
        The pipeline. Every subclass gets this for free because they
        inherit it from Agent. That is the power of inheritance -- you
        write the orchestration ONCE.
        """
        print(f"[{self.__class__.__name__}] Starting pipeline...")
        rows = self.scrape()
        self.df = self.to_dataframe(rows)
        ranked = self.rank(self.df)
        decision = self.decide(ranked)
        self.report(decision)


# ---------------------------------------------------------------------------
# SUBCLASS 1 -- ScoutAgent (hitters)
# ---------------------------------------------------------------------------

class ScoutAgent(Agent):
    """
    A hitter scout. Inherits the full pipeline from Agent but provides
    its own scrape(), rank(), and decide() methods.
    """

    def scrape(self) -> list[dict]:
        with open(self.data_path, "r") as f:
            soup = BeautifulSoup(f.read(), "html.parser")
        table = soup.find("table", id="stats")
        headers = [th.text.strip() for th in table.find("thead").find_all("th")]
        rows = []
        for tr in table.find("tbody").find_all("tr"):
            cells = [td.text.strip() for td in tr.find_all("td")]
            rows.append(dict(zip(headers, cells)))
        return rows

    def rank(self, df: pd.DataFrame) -> pd.DataFrame:
        df["value"] = (df["OBP"] * 100) + (df["HR"] * 2) + (df["RBI"] * 1.5)
        # Simple selection sort (descending by value).
        rows = df.to_dict("records")
        for i in range(len(rows)):
            max_idx = i
            for j in range(i + 1, len(rows)):
                if rows[j]["value"] > rows[max_idx]["value"]:
                    max_idx = j
            rows[i], rows[max_idx] = rows[max_idx], rows[i]
        return pd.DataFrame(rows)

    def decide(self, ranked_df: pd.DataFrame) -> dict:
        top = ranked_df.iloc[0]
        return {
            "pick": top["Player"],
            "reason": f"Best overall hitter with a value score of {top['value']:.1f}.",
        }


# ---------------------------------------------------------------------------
# SUBCLASS 2 -- PitcherScout (demonstrates polymorphism)
# ---------------------------------------------------------------------------

class PitcherScout(Agent):
    """
    A pitcher scout. It OVERRIDES rank() to use a completely different
    formula -- proving that polymorphism works: same pipeline, different
    behavior.

    NOTE: The bundled players.html only has hitters, so this class reuses
    the same data but pretends HR and RBI are bad (pitchers who give up
    fewer runs are better). This is just for demonstration.
    """

    def scrape(self) -> list[dict]:
        # Reuse the same HTML file for demo purposes.
        with open(self.data_path, "r") as f:
            soup = BeautifulSoup(f.read(), "html.parser")
        table = soup.find("table", id="stats")
        headers = [th.text.strip() for th in table.find("thead").find_all("th")]
        rows = []
        for tr in table.find("tbody").find_all("tr"):
            cells = [td.text.strip() for td in tr.find_all("td")]
            rows.append(dict(zip(headers, cells)))
        return rows

    def rank(self, df: pd.DataFrame) -> pd.DataFrame:
        # Pitchers who allow fewer HR and RBI are "better" in this demo.
        df["value"] = (df["BB"] * 2) - (df["HR"] * 3) - (df["RBI"] * 1)
        rows = df.to_dict("records")
        for i in range(len(rows)):
            max_idx = i
            for j in range(i + 1, len(rows)):
                if rows[j]["value"] > rows[max_idx]["value"]:
                    max_idx = j
            rows[i], rows[max_idx] = rows[max_idx], rows[i]
        return pd.DataFrame(rows)

    def decide(self, ranked_df: pd.DataFrame) -> dict:
        top = ranked_df.iloc[0]
        return {
            "pick": top["Player"],
            "reason": f"Lowest damage score among all players ({top['value']:.1f}).",
        }


# ---------------------------------------------------------------------------
# DEMO -- Run both scouts to see polymorphism in action
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("--- Hitter Scout ---")
    ScoutAgent().run()

    print("\n--- Pitcher Scout (same pipeline, different ranking) ---")
    PitcherScout().run()
