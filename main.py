from fastapi import FastAPI

app = FastAPI()

notes = [
    {
        "id": 1,
        "term": "Variable",
        "definition": "A variable is a name used to store or reference a value. Python variables do not require explicit type declarations.",
        "js_equivalent": "let / const",
        "tags": ["python", "basics", "variables"],
        "learned": False
    },
    {
        "id": 2,
        "term": "List",
        "definition": "A list is an ordered, mutable collection that can store multiple values, including values of different data types.",
        "js_equivalent": "Array",
        "tags": ["python", "data-structures", "collections"],
        "learned": False
    },
    {
        "id": 3,
        "term": "Dictionary",
        "definition": "A dictionary stores data as key-value pairs. Keys must be unique and hashable.",
        "js_equivalent": "Object / Map",
        "tags": ["python", "data-structures", "key-value"],
        "learned": False
    },
    {
        "id": 4,
        "term": "Tuple",
        "definition": "A tuple is an ordered collection that cannot be modified after creation. It is useful for storing fixed groups of values.",
        "js_equivalent": "No direct equivalent; a frozen array is somewhat similar.",
        "tags": ["python", "data-structures", "immutable"],
        "learned": False
    },
    {
        "id": 5,
        "term": "List Comprehension",
        "definition": "A concise way to create a new list by iterating over an iterable and optionally applying a condition.",
        "js_equivalent": "Array.map() / Array.filter()",
        "tags": ["python", "loops", "functional-programming"],
        "learned": False
    }
]

@app.get("/")
def root():
    return {"message": "Learrning Notebook API is running!"}


@app.get("/terms")
def get_terms(tag: str | None = None, q: str | None = None):
    # print(tag)
    results = []
    for note in notes:
        if tag and tag not in note["tags"]:
            print(note["id"])
            continue
        if q and q.lower() not in note["term"].lower():
            continue
        results.append(note)
    return results

@app.get("/terms/{term_id}")
def get_term(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            return note
    return { "message" : "Term not found"}

@app.post("/terms", status_code=201)
def add_term(note: dict):
    new_notes = { "id" : len(notes) + 1}
    new_notes.update(note)
    notes.append(new_notes)
    return new_notes