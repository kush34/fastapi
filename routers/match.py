from fastapi import APIRouter, Depends
from models.match import Match, UpdateBall
from db.mongo import match_collection
from bson import ObjectId
from middleware.token_verify import verify_user

router = APIRouter(
    prefix="/matches", tags=["matches"], dependencies=[Depends(verify_user)]
)


@router.post("/create")
def create_match(match: Match):
    """This Route creates a new match"""
    new_match = match_collection.insert_one(match.model_dump())

    return {"message": "new match created", "new_match": str(new_match.inserted_id)}


@router.post("/new-ball")
def update_match(data: UpdateBall):
    """Update match stats on each ball"""

    update_result = match_collection.find_one_and_update(
        {"_id": ObjectId(data.match_id)},
        {
            "$push": {
                "run_at_each_ball": data.runs,
                "balls": {
                    "runs": data.runs,
                    "speed": data.speed,
                    "batsman_id": data.batsman_id,
                    "bowler_id": data.bowler_id,
                },
            },
            "$inc": {
                "runs_scored": data.runs,
                "total_balls": 1,
                "number_of_boundary": 1 if data.runs in [4, 6] else 0,
            },
        },
        return_document=True,
    )

    if not update_result:
        return {"error": "match not found"}

    update_result["_id"] = str(update_result["_id"])
    return update_result
