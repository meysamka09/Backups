from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.models.team import Team
from app.models.team_member import TeamMember
from app.models.chat_room import ChatRoom
from app.utils.jwt import verify_token
from typing import List
from pydantic import BaseModel

router = APIRouter(prefix="/teams", tags=["Teams"])
security = HTTPBearer()

class TeamCreate(BaseModel):
    name: str
    description: str = None

class TeamUpdate(BaseModel):
    name: str = None
    description: str = None

class TeamResponse(BaseModel):
    id: int
    name: str
    description: str = None
    owner_id: int
    created_at: str
    members_count: int = 0

class TeamMemberAdd(BaseModel):
    user_id: int
    role: str = "member"

class TeamMemberResponse(BaseModel):
    id: int
    team_id: int
    user_id: int
    username: str
    email: str
    role: str
    joined_at: str

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    token = credentials.credentials
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    username = payload.get("sub")
    user = db.query(User).filter(User.username == username).first()
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user

def check_team_access(team_id: int, user_id: int, db: Session):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        return None, "Team not found"
    
    is_member = db.query(TeamMember).filter(
        TeamMember.team_id == team_id,
        TeamMember.user_id == user_id
    ).first()
    
    if team.owner_id != user_id and not is_member:
        return team, "You don't have access to this team"
    
    return team, None

@router.post("/", response_model=TeamResponse)
def create_team(
    team_data: TeamCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # ایجاد تیم
    team = Team(
        name=team_data.name,
        description=team_data.description,
        owner_id=current_user.id
    )
    db.add(team)
    db.flush()
    
    # اضافه کردن owner به عنوان عضو
    member = TeamMember(
        team_id=team.id,
        user_id=current_user.id,
        role="owner"
    )
    db.add(member)
    
    # ایجاد اتاق چت برای تیم
    chat_room = ChatRoom(team_id=team.id)
    db.add(chat_room)
    
    db.commit()
    db.refresh(team)
    
    return TeamResponse(
        id=team.id,
        name=team.name,
        description=team.description,
        owner_id=team.owner_id,
        created_at=str(team.created_at),
        members_count=1
    )

@router.get("/", response_model=list[TeamResponse])
def get_my_teams(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    teams = db.query(Team).join(
        TeamMember, Team.id == TeamMember.team_id
    ).filter(TeamMember.user_id == current_user.id).all()
    
    result = []
    for team in teams:
        member_count = db.query(TeamMember).filter(TeamMember.team_id == team.id).count()
        result.append(TeamResponse(
            id=team.id,
            name=team.name,
            description=team.description,
            owner_id=team.owner_id,
            created_at=str(team.created_at),
            members_count=member_count
        ))
    
    return result

@router.get("/{team_id}", response_model=TeamResponse)
def get_team(
    team_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    team, error = check_team_access(team_id, current_user.id, db)
    if error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=error)
    
    member_count = db.query(TeamMember).filter(TeamMember.team_id == team_id).count()
    
    return TeamResponse(
        id=team.id,
        name=team.name,
        description=team.description,
        owner_id=team.owner_id,
        created_at=str(team.created_at),
        members_count=member_count
    )

@router.put("/{team_id}", response_model=TeamResponse)
def update_team(
    team_id: int,
    team_data: TeamUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")
    
    if team.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only team owner can edit team")
    
    if team_data.name is not None:
        team.name = team_data.name
    if team_data.description is not None:
        team.description = team_data.description
    
    db.commit()
    db.refresh(team)
    
    member_count = db.query(TeamMember).filter(TeamMember.team_id == team_id).count()
    
    return TeamResponse(
        id=team.id,
        name=team.name,
        description=team.description,
        owner_id=team.owner_id,
        created_at=str(team.created_at),
        members_count=member_count
    )

@router.delete("/{team_id}")
def delete_team(
    team_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")
    
    if team.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only team owner can delete team")
    
    db.delete(team)
    db.commit()
    
    return {"message": "Team deleted successfully"}

@router.post("/{team_id}/members", response_model=TeamMemberResponse)
def add_member(
    team_id: int,
    member_data: TeamMemberAdd,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")
    
    user_member = db.query(TeamMember).filter(
        TeamMember.team_id == team_id,
        TeamMember.user_id == current_user.id
    ).first()
    
    if team.owner_id != current_user.id and (not user_member or user_member.role not in ["owner", "admin"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You don't have permission to add members")
    
    user_to_add = db.query(User).filter(User.id == member_data.user_id).first()
    if not user_to_add:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    existing = db.query(TeamMember).filter(
        TeamMember.team_id == team_id,
        TeamMember.user_id == member_data.user_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already in team")
    
    member = TeamMember(
        team_id=team_id,
        user_id=member_data.user_id,
        role=member_data.role
    )
    db.add(member)
    db.commit()
    db.refresh(member)
    
    return TeamMemberResponse(
        id=member.id,
        team_id=member.team_id,
        user_id=user_to_add.id,
        username=user_to_add.username,
        email=user_to_add.email,
        role=member.role,
        joined_at=str(member.joined_at)
    )

@router.get("/{team_id}/members", response_model=list[TeamMemberResponse])
def get_team_members(
    team_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    team, error = check_team_access(team_id, current_user.id, db)
    if error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=error)
    
    members = db.query(TeamMember, User).join(
        User, TeamMember.user_id == User.id
    ).filter(TeamMember.team_id == team_id).all()
    
    result = []
    for member, user in members:
        result.append(TeamMemberResponse(
            id=member.id,
            team_id=member.team_id,
            user_id=user.id,
            username=user.username,
            email=user.email,
            role=member.role,
            joined_at=str(member.joined_at)
        ))
    
    return result

@router.delete("/{team_id}/members/{user_id}")
def remove_member(
    team_id: int,
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")
    
    if team.owner_id != current_user.id and current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You don't have permission to remove members")
    
    if user_id == team.owner_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot remove team owner")
    
    member = db.query(TeamMember).filter(
        TeamMember.team_id == team_id,
        TeamMember.user_id == user_id
    ).first()
    
    if not member:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Member not found")
    
    db.delete(member)
    db.commit()
    
    return {"message": "Member removed successfully"}
