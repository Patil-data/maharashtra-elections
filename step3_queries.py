import sqlite3
import pandas as pd

db = sqlite3.connect("elections.db")

def run(name, sql):
    out = pd.read_sql(sql, db)
    out.to_csv(f"outputs/{name}.csv", index=False)
    print(f"\n== {name}")
    print(out.head(15).to_string(index=False))

run("seats_by_party", """
SELECT Year, Party, COUNT(*) AS seats
FROM results
WHERE Position = 1
GROUP BY Year, Party
ORDER BY Year, seats DESC
""")

run("vote_share", """
WITH totals AS (
    SELECT Year, SUM(Votes) AS all_votes FROM results GROUP BY Year
)
SELECT r.Year, r.Party,
       ROUND(100.0 * SUM(r.Votes) / t.all_votes, 1) AS vote_share
FROM results r JOIN totals t ON t.Year = r.Year
GROUP BY r.Year, r.Party
HAVING vote_share >= 3
ORDER BY r.Year, vote_share DESC
""")

run("close_seats", """
SELECT Year,
       SUM(CASE WHEN Margin_Percentage < 5 THEN 1 ELSE 0 END) AS close_seats,
       COUNT(*) AS total_seats,
       ROUND(AVG(Turnout_Percentage), 1) AS avg_turnout
FROM results WHERE Position = 1
GROUP BY Year ORDER BY Year
""")

run("closest_latest", """
SELECT Constituency_Name, Party, Candidate, Margin_Percentage,
       RANK() OVER (ORDER BY Margin_Percentage) AS closeness_rank
FROM results
WHERE Position = 1 AND Year = (SELECT MAX(Year) FROM results)
ORDER BY Margin_Percentage LIMIT 15
""")
