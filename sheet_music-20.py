# === Stage 20: Поиск по составу ===
# Project: SheetMusic
# Stage 20/59: find works for a given ensemble.
# Pure standard-library module: no external references.

from collections import defaultdict


class Work:
    __slots__ = ("title", "composer", "ensemble", "key")

    def __init__(self, title, composer, ensemble, key):
        self.title = title
        self.composer = composer
        self.ensemble = ensemble
        self.key = key

    def __repr__(self):
        return f"Work({self.title!r}, {self.composer!r}, {self.ensemble!r}, {self.key!r})"


class SheetMusic:
    def __init__(self):
        self._works = []
        self._by_ensemble = defaultdict(list)

    def add_work(self, work):
        self._works.append(work)
        self._by_ensemble[work.ensemble].append(work)

    def add(self, title, composer, ensemble, key):
        self.add_work(Work(title, composer, ensemble, key))

    def find_for_ensemble(self, ensemble):
        return [w for w in self._by_ensemble[ensemble] if w.ensemble == ensemble]

    def find_by_key(self, key):
        return [w for w in self._works if w.key.lower() == key.lower()]

    def find_by_composer(self, composer):
        return [w for w in self._works if w.composer.lower() == composer.lower()]

    def find_by_title(self, title):
        return [w for w in self._works if title.lower() in w.title.lower()]

    def list_ensembles(self):
        return sorted({w.ensemble for w in self._works})

    def list_keys(self):
        return sorted({w.key for w in self._works})

    def list_composers(self):
        return sorted({w.composer for w in self._works})

    def count(self):
        return len(self._works)


def build_demo_library():
    library = SheetMusic()
    library.add("Symphony No. 5", "Ludwig van Beethoven", "Symphony Orchestra", "Eb major")
    library.add("Symphony No. 9", "Ludwig van Beethoven", "Symphony Orchestra + Choir", "d minor")
    library.add("Moonlight Sonata", "Ludwig van Beethoven", "Solo Piano", "C# minor")
    library.add("Eine kleine Nachtmusik", "Wolfgang Amadeus Mozart", "String Quartet", "G major")
    library.add("Requiem", "Wolfgang Amadeus Mozart", "Choir + Orchestra", "D minor")
    library.add("Brandenburg Concerto No. 3", "Johann Sebastian Bach", "Baroque Ensemble", "G major")
    library.add("Fugue in G minor", "Johann Sebastian Bach", "Solo Piano", "G minor")
    library.add("Clair de Lune", "Claude Debussy", "Solo Piano", "F# minor")
    library.add("The Planets", "Gustav Holst", "Symphony Orchestra", "Es major")
    return library


if __name__ == "__main__":
    library = build_demo_library()
    print("Ensembles:", library.list_ensembles())
    print("Keys:", library.list_keys())
    print("Works for 'Symphony Orchestra':")
    for work in library.find_for_ensemble("Symphony Orchestra"):
        print(" -", work)
    print("Works by Beethoven:")
    for work in library.find_by_composer("beethoven"):
        print(" -", work)
    print("Works in 'c# minor':")
    for work in library.find_by_key("c# minor"):
        print(" -", work)
    print("Total works:", library.count())
