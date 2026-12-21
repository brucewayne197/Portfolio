# What to watch and what to play

Two small Python projects for movie nights and football warm-ups. Both run in a terminal, with no API keys.

## Run on Windows

Open a terminal in this folder with Python 3.11 or 3.12 installed.

    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python movies.py
    .venv\Scripts\python music.py
    .venv\Scripts\python -m unittest -v

On macOS or Linux use python3 to create the environment and .venv/bin/python for the remaining commands. Music alone needs only Python.

## Movie night

Try Dune. The first match is Dune Part Two because both have desert, politics and prophecy tags. Interstellar also shows up for space and survival. Try Jersey for a cricket connection.

Each of the 20 films has a short list of hand-picked themes. TF-IDF gives less weight to common tags. Cosine similarity compares the resulting vectors. The script skips the original film and anything with no shared tags. Results depend on the tags, so a shared theme does not guarantee a similar tone.

**Experiment** — Add a film to the films dictionary and rerun the tests. What changes if you remove politics from Dune?

## Warm-up queue

Choose football and energy 5 before a match, or night and 4 for Borderline. The script filters 18 tracks by mood, sorts by distance from your energy level and keeps one song per artist. Ties follow catalogue order. These are subjective ratings and simple rules. The script recommends titles and does not stream audio.

Enter a number to save a favourite and view saved tracks. SQLite stores them in music.db next to the script. A combined title and artist key prevents duplicate saves. Favourites do not affect ranking.

**Experiment** — Add a song to songs, then try two energy levels and compare the order.
