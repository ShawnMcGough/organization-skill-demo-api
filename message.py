def support_reply(member_id: str) -> str:
    return f"Your replacement request for member {member_id} is open. Reply here to add a photo."


if __name__ == "__main__":
    print(support_reply("72965183"))
