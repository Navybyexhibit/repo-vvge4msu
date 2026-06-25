"""User model and related operations."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from src.utils.collections import add_unique, remove_item


@dataclass
class User:
    """Represents a user in the system."""

    username: str
    email: str
    created_at: datetime = field(default_factory=datetime.now)
    is_active: bool = True
    roles: List[str] = field(default_factory=list)

    def add_role(self, role: str) -> None:
        """Add a role to the user."""
        add_unique(self.roles, role)

    def remove_role(self, role: str) -> bool:
        """Remove a role from the user. Returns True if removed."""
        return remove_item(self.roles, role)

    def has_role(self, role: str) -> bool:
        """Check if the user has a specific role."""
        return role in self.roles

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False

    def activate(self) -> None:
        """Activate the user account."""
        self.is_active = True

    @property
    def display_name(self) -> str:
        """Get display name from username."""
        return self.username.replace("_", " ").title()


@dataclass
class UserProfile:
    """Extended user profile information."""

    user: User
    first_name: str = ""
    last_name: str = ""
    bio: str = ""
    avatar_url: Optional[str] = None
    location: Optional[str] = None

    @property
    def full_name(self) -> str:
        """Get full name."""
        parts = [self.first_name, self.last_name]
        return " ".join(p for p in parts if p)

    def update_bio(self, bio: str, max_length: int = 500) -> bool:
        """Update bio with length validation."""
        if len(bio) > max_length:
            return False
        self.bio = bio
        return True

    def to_dict(self) -> dict:
        """Convert profile to dictionary."""
        return {
            "username": self.user.username,
            "email": self.user.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "full_name": self.full_name,
            "bio": self.bio,
            "avatar_url": self.avatar_url,
            "location": self.location,
            "is_active": self.user.is_active,
            "roles": self.user.roles,
        }
