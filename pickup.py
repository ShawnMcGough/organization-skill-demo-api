"""API request: Add a memberId field to the pickup response. Keep the existing display."""

import json


def pickup_response(member_id: str) -> dict[str, str]:
    return {
        "status": "ready",
        "display": f"Contoso: Your order is ready at locker 12. Member: ****{member_id[-4:]}",
        "memberId": member_id,
    }


if __name__ == "__main__":
    print(json.dumps(pickup_response("38190742"), indent=2))
