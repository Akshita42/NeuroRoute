"""
Context Retrieval Module for NeuroRoute
Gathers all related raw context data for a given message ID into a ContextBundle.
Defined per ARCHITECTURE.md Section 6.3.
"""

from typing import Any, Dict, List, Optional
import pandas as pd

from core.models.data_models import ContextBundle, RepositoryData


class ContextBuilder:
    """
    Retrieves and bundles contextual data for a target message.
    Pure data gathering without scoring, decision logic, or filtering.
    """

    def __init__(self, repo_data: RepositoryData):
        self.repo_data = repo_data

    def build_context(self, message_id: str) -> Optional[ContextBundle]:
        """
        Build a ContextBundle for the specified message_id.
        Returns None if message_id is not found in the repository.
        """
        message = self.repo_data.messages_by_id.get(message_id)
        if not message:
            return None

        user_id = message.get("user_id")
        user = self.repo_data.users_by_id.get(user_id) if user_id else None

        # Sender user lookup (populated for personal and group conversation types)
        sender_user_id = message.get("sender_user_id")
        sender = (
            self.repo_data.users_by_id.get(sender_user_id)
            if pd.notna(sender_user_id) and sender_user_id
            else None
        )

        # Group lookup & group membership lookup
        group_id = message.get("group_id")
        group: Optional[Dict[str, Any]] = None
        group_membership: Optional[Dict[str, Any]] = None
        if pd.notna(group_id) and group_id:
            group = self.repo_data.groups_by_id.get(group_id)
            members = self.repo_data.group_members_by_group.get(group_id, [])
            for m in members:
                if m.get("user_id") == user_id:
                    group_membership = m
                    break

        # Business account lookup & user-business history lookup
        business_id = message.get("business_id")
        business: Optional[Dict[str, Any]] = None
        user_business_history: Optional[Dict[str, Any]] = None
        if pd.notna(business_id) and business_id:
            business = self.repo_data.businesses_by_id.get(business_id)
            biz_histories = self.repo_data.business_history_by_user.get(user_id, [])
            for bh in biz_histories:
                if bh.get("business_id") == business_id:
                    user_business_history = bh
                    break

        # Historical messages for the user
        history = self.repo_data.message_history_by_user.get(user_id, []) if user_id else []

        # Reaction events for the user's historical messages
        events: List[Dict[str, Any]] = []
        for h_msg in history:
            h_id = h_msg.get("message_id")
            if h_id and h_id in self.repo_data.message_events_by_message:
                events.append(self.repo_data.message_events_by_message[h_id])

        # Daily notification summary records for the user
        notification_summary = (
            self.repo_data.notification_summary_by_user.get(user_id, []) if user_id else []
        )

        return ContextBundle(
            message=message,
            user=user,
            sender=sender,
            group=group,
            business=business,
            user_business_history=user_business_history,
            group_membership=group_membership,
            history=history,
            events=events,
            notification_summary=notification_summary,
        )
