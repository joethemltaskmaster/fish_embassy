from django.contrib.auth import get_user_model

User = get_user_model()

target_users = ["Akpe_san", "mich_olu"]

for username in target_users:

    try:
        user = User.objects.get(username__iexact=username)
    except User.DoesNotExist:
        print(f"\nUser not found: {username}")
        continue

    print(f"\nUser: {user.get_username()}")

    for relation in user._meta.related_objects:

        accessor = relation.get_accessor_name()

        if not accessor:
            continue

        try:
            related = getattr(user, accessor)

            if hasattr(related, "count") and callable(related.count):
                count = related.count()
            else:
                count = 1 if related is not None else 0

        except relation.related_model.DoesNotExist:
            count = 0

        except Exception as exc:
            count = f"Needs inspection: {type(exc).__name__}"

        on_delete = relation.field.remote_field.on_delete

        print(
            relation.related_model._meta.label,
            "Records:", count,
            "Deletion rule:", on_delete.__name__
        )
