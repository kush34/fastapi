from pydantic import BaseModel, EmailStr, Field
from typing import List

class Ball(BaseModel):
    runs: int
    speed: int
    batsman_id: str
    bowler_id: str
    
    
class Match(BaseModel):
    total_balls: int
    number_of_boundary: int
    wickets: int
    runs_scored: int
    run_at_each_ball: List[int]
    balls: List[Ball]  # <-- important upgrade
    users: List[int]

class UpdateBall(BaseModel):
    match_id: str
    runs: int
    speed: int
    batsman_id: str
    bowler_id: str