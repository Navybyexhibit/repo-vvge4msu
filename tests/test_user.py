"""Unit tests for user model."""

from datetime import datetime

import pytest

from src.models.user import User, UserProfile


class TestUser:
    def setup_method(self):
        self.user = User(username="john_doe", email="john@example.com")

    def test_creation(self):
        assert self.user.username == "john_doe"
        assert self.user.email == "john@example.com"
        assert self.user.is_active is True
        assert self.user.roles == []
        assert isinstance(self.user.created_at, datetime)

    def test_add_role(self):
        self.user.add_role("admin")
        assert "admin" in self.user.roles

    def test_add_duplicate_role(self):
        self.user.add_role("admin")
        self.user.add_role("admin")
        assert self.user.roles.count("admin") == 1

    def test_remove_role(self):
        self.user.add_role("admin")
        result = self.user.remove_role("admin")
        assert result is True
        assert "admin" not in self.user.roles

    def test_remove_nonexistent_role(self):
        result = self.user.remove_role("admin")
        assert result is False

    def test_has_role(self):
        self.user.add_role("editor")
        assert self.user.has_role("editor") is True
        assert self.user.has_role("admin") is False

    def test_deactivate(self):
        self.user.deactivate()
        assert self.user.is_active is False

    def test_activate(self):
        self.user.deactivate()
        self.user.activate()
        assert self.user.is_active is True

    def test_display_name(self):
        assert self.user.display_name == "John Doe"

    def test_display_name_no_underscore(self):
        user = User(username="alice", email="alice@example.com")
        assert user.display_name == "Alice"


class TestUserProfile:
    def setup_method(self):
        self.user = User(username="jane_doe", email="jane@example.com")
        self.profile = UserProfile(
            user=self.user, first_name="Jane", last_name="Doe"
        )

    def test_full_name(self):
        assert self.profile.full_name == "Jane Doe"

    def test_full_name_first_only(self):
        profile = UserProfile(user=self.user, first_name="Jane")
        assert profile.full_name == "Jane"

    def test_full_name_empty(self):
        profile = UserProfile(user=self.user)
        assert profile.full_name == ""

    def test_update_bio(self):
        self.profile.update_bio("Hello, I'm Jane!")
        assert self.profile.bio == "Hello, I'm Jane!"

    def test_update_bio_too_long_raises(self):
        with pytest.raises(ValueError, match="bio exceeds maximum length"):
            self.profile.update_bio("x" * 501)

    def test_update_bio_custom_max_raises(self):
        with pytest.raises(ValueError, match="bio exceeds maximum length"):
            self.profile.update_bio("short", max_length=3)

    def test_to_dict(self):
        self.profile.update_bio("Hello")
        d = self.profile.to_dict()
        assert d["username"] == "jane_doe"
        assert d["email"] == "jane@example.com"
        assert d["first_name"] == "Jane"
        assert d["last_name"] == "Doe"
        assert d["full_name"] == "Jane Doe"
        assert d["bio"] == "Hello"
        assert d["avatar_url"] is None
        assert d["location"] is None
        assert d["is_active"] is True
        assert d["roles"] == []
