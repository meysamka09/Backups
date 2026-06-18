
    # relationships
    assignee = relationship("User", foreign_keys=[assigned_to])
    team = relationship("Team", foreign_keys=[team_id])
