"""Declarative base shared by all models (Section 6.8)."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for the seven TestWarden tables."""
