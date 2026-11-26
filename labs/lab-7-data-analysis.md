# Lab 7 (optional): Data analysis with Copilot (30 min)

**Goal:** Use Copilot to explore, clean and analyse a messy dataset, and practise checking numbers it gives you.
**You need:** Python with pandas, `outages.csv` from your trainer, and a terminal open in your project.

> **Data safety.** Use only the file from your trainer. It is made up. Don't paste real company or customer data into chat unless your organisation says you may.

## Steps

1. **Set up (2 min).** Make a branch and put the data in place.
   <details><summary>Need more detail?</summary>

   ```bash
   git switch -c lab7 training-start
   mkdir -p data analysis
   ```

   Copy `outages.csv` into `data/`. If pandas isn't installed: `python -m pip install pandas`.

   Each row is one power outage: when it started and ended, the region, the cause, how many customers were affected and which crew fixed it.
   </details>

2. **Look before you change anything (4 min).** Ask Copilot to load the file and describe it.
   <details><summary>Need more detail?</summary>

   In Agent mode, paste:

   > Write `analysis/explore.py`. It loads `data/outages.csv` with pandas and prints the shape, the column types, the number of missing values per column and the number of duplicate rows. Don't modify the file. Run it and show me the output.

   Now check the answer yourself. Run `wc -l data/outages.csv` yourself. It should show one line more than the row count Copilot reports, because of the header. Always have one number that didn't come from Copilot.
   </details>

3. **Find what's wrong (6 min).** Ask Copilot to look for problems, and make it show evidence.
   <details><summary>Need more detail?</summary>

   > List anything in this data that looks wrong or inconsistent. For each item, show the code and the output that proves it. Don't change the data yet.

   There are five planted problems. Write down the ones you find, then see if you found all five. If you missed some, try the second-opinion move from Lab 1: open a fresh chat and ask what a careful analyst would check first.

   A claim without code and output is a guess. Reject it.
   </details>

4. **Clean it (8 min).** Write a cleaning script with Copilot, using the rules below.
   <details><summary>Need more detail?</summary>

   In real work you'd ask the data owner what to do. Today, so everyone can compare numbers, use these rules:

   - Drop exact duplicate rows.
   - Drop rows where the outage ends before it starts.
   - Tidy the region names so each region has one spelling.
   - Treat a `customers_affected` value above 100,000 as a typo: set it to empty.
   - Leave other missing values empty. Don't invent numbers.

   A structured prompt works better than "clean this":

   > Context: `data/outages.csv` has outage records, and I found some problems with it.
   > Goal: write `analysis/clean.py` that applies the rules below and saves `data/outages_clean.csv`. Add a `duration_hours` column.
   > Constraints: pandas only. Print the row count after every step, so nothing disappears silently.
   > Why: I need to explain to someone exactly what was removed.
   > Rules: (paste the list above)

   Run it. Read the printed counts.
   </details>

5. **Answer three questions (7 min).** Get the code and the number for each one.
   <details><summary>Need more detail?</summary>

   Write `analysis/answers.py` with Copilot. It prints the answer to:

   1. Which region has the longest **median** outage duration, in hours?
   2. What percentage of outages were caused by weather?
   3. How many customers were affected in total, per region?

   If Copilot gives you an answer in chat without running code, ask it to run the code. Keep the script so you can rerun it.
   </details>

6. **Check one answer a second way (3 min).** Pick one of the three and compute it in a different way.
   <details><summary>Need more detail?</summary>

   Ideas: filter the cleaned CSV in a spreadsheet, work out one region by hand from a few rows, or ask a fresh chat to compute the same number from scratch and compare. Then ask Copilot:

   > How could this analysis be wrong, even though the code runs? List three ways.

   Commit your work: `git add -A && git commit -m "lab7 analysis"`.
   </details>

## Check

- [ ] You found all five problems, or you can say which ones you missed
- [ ] `data/outages_clean.csv` exists and your script prints a row count after each step
- [ ] You have three answers, each produced by code you can rerun
- [ ] You checked one answer a second way

<details><summary>Check numbers (open after you have your own)</summary>

**The five planted problems:** exact duplicate rows, outages that end before they start, region names with different capital letters or trailing spaces, missing `customers_affected` values, and one absurdly large `customers_affected` value.

**Row counts with the rules above:** 512 rows in the file, 500 after duplicates, 490 after dropping bad times.

**Answers:**

| Question | Answer |
|---|---|
| Longest median duration | North, 2.87 hours (East 2.35, South 2.03, West 1.75) |
| Share caused by weather | 36.5% |
| Customers affected, per region | North 45,812; East 39,493; South 34,705; West 30,601 |

If your numbers differ, check which rules you applied first. A different rule gives a different, equally valid answer.
</details>

## Stretch

- Ask Copilot for a chart of outages per month, then check that the chart matches your numbers.
- Write a test that fails if `outages_clean.csv` has any outage with a negative duration.
- Add one line to your instructions file: "When cleaning data, print row counts after every step and never drop rows silently." Redo step 4 and see what changes.
- Try Plan mode before step 4. Does reading the plan first change what you ask for?

## Tip for the wall

Write one tip about checking numbers Copilot gives you. Add it before you leave.
