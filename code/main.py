"""
NeuroRoute Application Entry Point
Single application entry point.
"""

import sys
from pathlib import Path

# Ensure code/ directory is in Python path for imports
CODE_DIR = Path(__file__).resolve().parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from core.data.loader import load_repository_data
from core.retrieval.context import ContextBuilder


def main() -> None:
    """Application entry point and Sprint 2 ContextBuilder demo."""
    # 1. Load Repository Data
    repo_data = load_repository_data()

    # 2. Initialize ContextBuilder
    builder = ContextBuilder(repo_data)

    # 3. Demo: Build ContextBundle for a sample message (e.g. msg_023)
    sample_msg_id = "msg_023"
    context_bundle = builder.build_context(sample_msg_id)

    print(f"\n=== ContextBundle Demo for Message: {sample_msg_id} ===")
    if context_bundle:
        print(f"Message ID               : {context_bundle.message.get('message_id')}")
        print(f"Conversation Type        : {context_bundle.message.get('conversation_type')}")
        print(f"User ID (Recipient)      : {context_bundle.user.get('user_id') if context_bundle.user else None}")
        print(f"Sender User ID           : {context_bundle.sender.get('user_id') if context_bundle.sender else None}")
        print(f"Group ID                 : {context_bundle.group.get('group_id') if context_bundle.group else None}")
        print(f"Business ID              : {context_bundle.business.get('business_id') if context_bundle.business else None}")
        print(f"User-Business History    : {'Present' if context_bundle.user_business_history else None}")
        print(f"Group Membership         : {'Present' if context_bundle.group_membership else None}")
        print(f"Historical Messages Count: {len(context_bundle.history)}")
        print(f"Message Events Count     : {len(context_bundle.events)}")
        print(f"Notification Summary Rows: {len(context_bundle.notification_summary)}")
    else:
        print(f"Message '{sample_msg_id}' not found.")
    print("====================================================\n")


if __name__ == "__main__":
    main()
