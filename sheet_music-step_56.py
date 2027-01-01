# === Stage 56: Вспомогательные функции ===
# Project: SheetMusic
def format_work(work):
    return (
        f"{work['title']} "
        f"by {work['composer']} "
        f"for {work['ensemble']} "
        f"in {work['key']}"
    )


def find_work_by_title(works, title):
    for work in works:
        if work["title"] == title:
            return work
    return None


def find_work_by_composer(works, composer):
    return next((work for work in works if work["composer"] == composer), None)


def find_work_by_ensemble(works, ensemble):
    return next((work for work in works if work["ensemble"] == ensemble), None)


def find_work_by_key(works, key):
    return next((work for work in works if work["key"] == key), None)


def find_work(works, title=None, composer=None, ensemble=None, key=None):
    match = None
    if title is not None:
        match = find_work_by_title(works, title)
    elif composer is not None:
        match = find_work_by_composer(works, composer)
    elif ensemble is not None:
        match = find_work_by_ensemble(works, ensemble)
    elif key is not None:
        match = find_work_by_key(works, key)
    return match


def find_execution(executions, work_title):
    for execution in executions:
        if execution["work"] == work_title:
            return execution
    return None


def add_execution(executions, work_title, performer, date):
    executions.append(
        {
            "work": work_title,
            "performer": performer,
            "date": date,
        }
    )
    return executions


def execution_count(executions, work_title):
    return sum(1 for execution in executions if execution["work"] == work_title)


def works_by_composer(works, composer):
    return [work for work in works if work["composer"] == composer]


def works_by_key(works, key):
    return [work for work in works if work["key"] == key]


def works_by_ensemble(works, ensemble):
    return [work for work in works if work["ensemble"] == ensemble]


def all_composers(works):
    return sorted({work["composer"] for work in works})


def all_ensembles(works):
    return sorted({work["ensemble"] for work in works})


def all_keys(works):
    return sorted({work["key"] for work in works})


def latest_execution(executions):
    return max(executions, key=lambda execution: execution["date"], default=None)


def first_execution(executions):
    return min(executions, key=lambda execution: execution["date"], default=None)
