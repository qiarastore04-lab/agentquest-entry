import os
ENTRY = "Reward a 7-day check-in streak with a rare animated badge users can display on their profile, so missing a day actually costs them something visible."
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
