"""
Data Loader Module for NeuroRoute
Loads CSV datasets from dataset/ directory, validates files, and builds specified lookup indexes.
"""

from pathlib import Path
from typing import Any, Dict, List
import pandas as pd

from core.config import (
    MESSAGES_CSV,
    USERS_CSV,
    GROUPS_CSV,
    GROUP_MEMBERS_CSV,
    BUSINESS_ACCOUNTS_CSV,
    USER_BUSINESS_HISTORY_CSV,
    MESSAGE_HISTORY_CSV,
    MESSAGE_EVENTS_CSV,
    IMAGES_CSV,
    VOICE_NOTES_CSV,
    DAILY_NOTIFICATION_SUMMARY_CSV,
)
from core.models.data_models import RepositoryData


def _load_csv(path: Path) -> pd.DataFrame:
    """Read a CSV file with validation."""
    if not path.exists():
        raise FileNotFoundError(f"Required dataset file is missing: '{path.name}' at path '{path}'")
    try:
        return pd.read_csv(path)
    except Exception as e:
        raise ValueError(f"Failed to read dataset CSV file '{path.name}': {e}") from e


def load_repository_data() -> RepositoryData:
    """
    Load all dataset CSVs, build specified lookup indexes, and return RepositoryData instance.
    """
    # 1. Load CSVs into DataFrames with validation
    messages_df = _load_csv(MESSAGES_CSV)
    users_df = _load_csv(USERS_CSV)
    groups_df = _load_csv(GROUPS_CSV)
    group_members_df = _load_csv(GROUP_MEMBERS_CSV)
    businesses_df = _load_csv(BUSINESS_ACCOUNTS_CSV)
    user_business_history_df = _load_csv(USER_BUSINESS_HISTORY_CSV)
    message_history_df = _load_csv(MESSAGE_HISTORY_CSV)
    message_events_df = _load_csv(MESSAGE_EVENTS_CSV)
    images_df = _load_csv(IMAGES_CSV)
    voice_notes_df = _load_csv(VOICE_NOTES_CSV)
    notification_summary_df = _load_csv(DAILY_NOTIFICATION_SUMMARY_CSV)

    # 2. Build specified lookup indexes
    messages_by_id: Dict[str, Dict[str, Any]] = {
        row["message_id"]: row for row in messages_df.to_dict(orient="records")
    }

    users_by_id: Dict[str, Dict[str, Any]] = {
        row["user_id"]: row for row in users_df.to_dict(orient="records")
    }

    groups_by_id: Dict[str, Dict[str, Any]] = {
        row["group_id"]: row for row in groups_df.to_dict(orient="records")
    }

    businesses_by_id: Dict[str, Dict[str, Any]] = {
        row["business_id"]: row for row in businesses_df.to_dict(orient="records")
    }

    images_by_id: Dict[str, str] = {
        row["image_id"]: row["file_path"] for row in images_df.to_dict(orient="records")
    }

    voice_notes_by_id: Dict[str, str] = {
        row["voice_note_id"]: row["file_path"] for row in voice_notes_df.to_dict(orient="records")
    }

    group_members_by_group: Dict[str, List[Dict[str, Any]]] = {}
    for row in group_members_df.to_dict(orient="records"):
        gid = row["group_id"]
        if gid not in group_members_by_group:
            group_members_by_group[gid] = []
        group_members_by_group[gid].append(row)

    business_history_by_user: Dict[str, List[Dict[str, Any]]] = {}
    for row in user_business_history_df.to_dict(orient="records"):
        uid = row["user_id"]
        if uid not in business_history_by_user:
            business_history_by_user[uid] = []
        business_history_by_user[uid].append(row)

    message_history_by_user: Dict[str, List[Dict[str, Any]]] = {}
    for row in message_history_df.to_dict(orient="records"):
        uid = row["user_id"]
        if uid not in message_history_by_user:
            message_history_by_user[uid] = []
        message_history_by_user[uid].append(row)

    message_events_by_message: Dict[str, Dict[str, Any]] = {
        row["message_id"]: row for row in message_events_df.to_dict(orient="records")
    }

    notification_summary_by_user: Dict[str, List[Dict[str, Any]]] = {}
    for row in notification_summary_df.to_dict(orient="records"):
        uid = row["user_id"]
        if uid not in notification_summary_by_user:
            notification_summary_by_user[uid] = []
        notification_summary_by_user[uid].append(row)

    # 3. Construct RepositoryData object
    repo_data = RepositoryData(
        messages=messages_df,
        users=users_df,
        groups=groups_df,
        group_members=group_members_df,
        businesses=businesses_df,
        user_business_history=user_business_history_df,
        message_history=message_history_df,
        message_events=message_events_df,
        images=images_df,
        voice_notes=voice_notes_df,
        notification_summary=notification_summary_df,
        messages_by_id=messages_by_id,
        users_by_id=users_by_id,
        groups_by_id=groups_by_id,
        businesses_by_id=businesses_by_id,
        images_by_id=images_by_id,
        voice_notes_by_id=voice_notes_by_id,
        group_members_by_group=group_members_by_group,
        business_history_by_user=business_history_by_user,
        message_history_by_user=message_history_by_user,
        message_events_by_message=message_events_by_message,
        notification_summary_by_user=notification_summary_by_user,
    )

    # 4. Print summary of loaded records
    print("=== Repository Data Loaded Successfully ===")
    print(f"  messages.csv                  : {len(messages_df)} records")
    print(f"  users.csv                     : {len(users_df)} records")
    print(f"  groups.csv                    : {len(groups_df)} records")
    print(f"  group_members.csv             : {len(group_members_df)} records")
    print(f"  business_accounts.csv         : {len(businesses_df)} records")
    print(f"  user_business_history.csv     : {len(user_business_history_df)} records")
    print(f"  message_history.csv           : {len(message_history_df)} records")
    print(f"  message_events.csv            : {len(message_events_df)} records")
    print(f"  images.csv                    : {len(images_df)} records")
    print(f"  voice_notes.csv               : {len(voice_notes_df)} records")
    print(f"  daily_notification_summary.csv: {len(notification_summary_df)} records")
    print("==========================================")

    return repo_data
