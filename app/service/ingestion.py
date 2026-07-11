import json

from app.models.requirement import Requirement


def load_requirements(db, json_path):
    with open(json_path, "r") as file:
        requirements = json.load(file)

    # Avoid duplicate loading
    if db.query(Requirement).first():
        print("Requirements already loaded.")
        return

    for req in requirements:
        requirement = Requirement(
            id=req["id"],
            category=req["category"],
            priority=req["priority"],
            text=req["text"],
        )

        db.add(requirement)

    db.commit()

    print("Requirements loaded successfully!")
    