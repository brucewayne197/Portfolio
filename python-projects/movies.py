"""Find films that share themes with a favourite."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Short tags keep the reasons readable and avoid plot spoilers.
films = {
    "Dune": "desert prophecy politics survival space",
    "Dune Part Two": "desert prophecy politics rebellion power",
    "Blade Runner 2049": "identity dystopia mystery future",
    "Arrival": "language aliens time family",
    "Interstellar": "space time family survival",
    "The Martian": "space survival science isolation",
    "The Dark Knight": "gotham crime sacrifice chaos",
    "Batman Begins": "gotham crime fear identity",
    "The Dark Knight Rises": "gotham rebellion sacrifice fear",
    "Inception": "dreams time family heist",
    "The Prestige": "rivalry obsession sacrifice identity",
    "Memento": "memory identity crime mystery",
    "Eega": "revenge love fantasy rivalry",
    "Baahubali": "fantasy politics rebellion power",
    "RRR": "rebellion friendship sacrifice revenge",
    "Jersey": "cricket family comeback sacrifice",
    "Chak De India": "hockey comeback teamwork rivalry",
    "Lagaan": "cricket teamwork rebellion survival",
    "Anukokunda Oka Roju": "memory mystery crime",
    "Mad Max Fury Road": "desert survival rebellion dystopia",
}


def recommend(title, limit=3):
    names = list(films)
    lookup = {name.casefold(): name for name in names}
    favourite = lookup.get(title.strip().casefold())
    if favourite is None:
        raise ValueError("Choose a film from the list.")

    matrix = TfidfVectorizer().fit_transform(films.values())
    scores = cosine_similarity(matrix[names.index(favourite)], matrix)[0]
    matches = []
    for index in scores.argsort()[::-1]:
        name = names[index]
        if name == favourite or scores[index] <= 0:
            continue
        shared = set(films[favourite].split()).intersection(films[name].split())
        matches.append((name, sorted(shared)))
    return matches[:limit]


if __name__ == "__main__":
    print(" • ".join(films))
    try:
        for name, reasons in recommend(input("What did you enjoy? ")):
            print(name, "-", ", ".join(reasons))
    except ValueError as error:
        print(error)
