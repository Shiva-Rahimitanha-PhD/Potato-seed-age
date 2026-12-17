# Potato seed age: how accurate does an emergence date need to be?

The age of potato seed runs from emergence of the seed crop to planting the next spring, and older seed needs a lower seed rate. This small simulation asks how far errors in an estimated emergence date carry through to the seed rate, and when an estimate stops being better than assuming one age for every seed stock.

![Seed rate error against emergence date error](seed_rate_error.png)

**Result:** the estimate beats the simple baseline only while its error is smaller than the real spread of ages between stocks (15 days in this example). With the strongest response, a typical error of 7 days gives a mean seed rate error of about 5%.

**This is a learning project, not agronomic advice.** One response (30% more stems for 30 extra days, Vales Sovereign) comes from [Farmers Weekly](https://fwi.co.uk/arable/chronological-age-improves-predictability-in-potato-production). The other responses and the 15-day spread are assumptions.

## Run it

```
pip install -r requirements.txt
jupyter notebook emergence_error.ipynb
python -m pytest
```

## Files

- `emergence_error.ipynb`: the analysis, with results
- `seed_age.py`: the model
- `test_seed_age.py`: checks on the model

## How it was made

The starter version was written with help from Claude, an AI assistant. Later changes are my own and are shown in the commit history.
