from django.db import transaction
from django.contrib.auth import get_user_model

User = get_user_model()

target_usernames = {"Akpe_san", "mich_olu"}

users = list(
    User.objects.filter(username__in=target_usernames)
)

found_usernames = {user.username for user in users}

if found_usernames != target_usernames:
    raise ValueError(
        f"Account mismatch. Expected {target_usernames}, "
        f"found {found_usernames}"
    )

if any(user.is_superuser for user in users):
    raise PermissionError(
        "One of these accounts is a superuser. "
        "Review its privileges before deleting."
    )

with transaction.atomic():
    deleted_count, deleted_details = User.objects.filter(
        pk__in=[user.pk for user in users]
    ).delete()

print("Deletion completed.")
print("Total database objects deleted:", deleted_count)
print("Deletion breakdown:", deleted_details)