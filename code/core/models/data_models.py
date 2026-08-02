"""
Core Data Models for NeuroRoute Architecture.
Strict typed contract classes defined in ARCHITECTURE.md Section 5.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
import pandas as pd


@dataclass
class RepositoryData:
    """RepositoryData contract defined in ARCHITECTURE.md §5."""
    messages: pd.DataFrame
    users: pd.DataFrame
    groups: pd.DataFrame
    group_members: pd.DataFrame
    businesses: pd.DataFrame
    user_business_history: pd.DataFrame
    message_history: pd.DataFrame
    message_events: pd.DataFrame
    images: pd.DataFrame
    voice_notes: pd.DataFrame
    notification_summary: pd.DataFrame

    # Lookup Indexes
    messages_by_id: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    users_by_id: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    groups_by_id: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    businesses_by_id: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    images_by_id: Dict[str, str] = field(default_factory=dict)
    voice_notes_by_id: Dict[str, str] = field(default_factory=dict)
    group_members_by_group: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    business_history_by_user: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    message_history_by_user: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    message_events_by_message: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    notification_summary_by_user: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)


@dataclass
class MediaSummary:
    """MediaSummary contract defined in ARCHITECTURE.md §5."""
    media_type: str
    summary: Optional[str]
    transcript: Optional[str]
    contains_qr: bool
    extracted_text: Optional[str]
    metadata: Dict[str, Any]


@dataclass
class ContextBundle:
    """ContextBundle contract defined in ARCHITECTURE.md §5."""
    message: Dict[str, Any]
    user: Optional[Dict[str, Any]] = None
    sender: Optional[Dict[str, Any]] = None
    group: Optional[Dict[str, Any]] = None
    business: Optional[Dict[str, Any]] = None
    user_business_history: Optional[Dict[str, Any]] = None
    group_membership: Optional[Dict[str, Any]] = None
    history: List[Dict[str, Any]] = field(default_factory=list)
    events: List[Dict[str, Any]] = field(default_factory=list)
    notification_summary: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class BehaviorProfile:
    """BehaviorProfile contract defined in ARCHITECTURE.md §5."""
    family_priority: float
    promotion_affinity: float
    business_trust: float
    voice_preference: float
    image_engagement: float
    group_importance: float
    trust_score: float
    notification_fatigue: float


@dataclass
class BehaviorState:
    """BehaviorState contract defined in ARCHITECTURE.md §5."""
    state: str
    confidence: float
    state_scores: Dict[str, float]


@dataclass
class RiskAssessment:
    """RiskAssessment contract defined in ARCHITECTURE.md §5."""
    risk_score: float
    scam_score: float
    spam_score: float
    media_risk: float
    business_trust: float
    forward_risk: float


@dataclass
class Evidence:
    """Evidence contract defined in ARCHITECTURE.md §5."""
    message_ids: List[str]
    similarity_scores: List[float]
    retrieval_reason: str


@dataclass
class DecisionCard:
    """DecisionCard contract defined in ARCHITECTURE.md §5."""
    message_summary: Dict[str, Any]
    media_summary: Optional[MediaSummary]
    context: ContextBundle
    behavior_profile: BehaviorProfile
    behavior_state: BehaviorState
    risk: RiskAssessment
    evidence: Evidence
    metadata: Dict[str, Any]
