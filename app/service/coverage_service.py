from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.requirement import Requirement
from app.models.testcase import TestCase
from app.utils.logger import logger
def get_coverage_report(db: Session):
    logger.info("Generating coverage report")

    total_requirements = db.query(Requirement).count()

    covered_requirement_ids = (
        db.query(TestCase.requirement_id)
        .distinct()
        .all()
    )

    covered_ids = {
        req[0]
        for req in covered_requirement_ids
    }

    all_requirements = db.query(Requirement).all()

    covered = []
    uncovered = []

    for req in all_requirements:

        if req.id in covered_ids:
            covered.append(req.id)
        else:
            uncovered.append(req.id)

    testcases_per_requirement = (
        db.query(
            TestCase.requirement_id,
            func.count(TestCase.id)
        )
        .group_by(TestCase.requirement_id)
        .all()
    )

    category_counts = (
        db.query(
            Requirement.category,
            func.count(TestCase.id)
        )
        .join(
            TestCase,
            Requirement.id == TestCase.requirement_id
        )
        .group_by(Requirement.category)
        .all()
    )

    return {
        "total_requirements": total_requirements,
        "covered_requirements": covered,
        "uncovered_requirements": uncovered,
        "coverage_percent": (
            (len(covered) / total_requirements * 100)
            if total_requirements else 0
        ),
        "testcases_per_requirement": [
            {
                "requirement_id": r,
                "count": c
            }
            for r, c in testcases_per_requirement
        ],
        "testcases_per_category": [
            {
                "category": cat,
                "count": count
            }
            for cat, count in category_counts
        ]
    }

    # log the computed coverage
    try:
        coverage_percent = (
            (len(covered) / total_requirements * 100)
            if total_requirements else 0
        )
        logger.info(f"Coverage generated successfully ({coverage_percent:.2f}%)")
    except Exception:
        # avoid crashing the service due to logging
        logger.exception("Failed to log coverage percent")
        