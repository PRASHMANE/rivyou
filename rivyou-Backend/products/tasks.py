from celery import shared_task
from django.contrib.auth.models import User
from .models import SearchHistory


@shared_task(bind=True, max_retries=3)
def save_search_history(self, user_id, query):
    try:
        user = User.objects.get(id=user_id)

        SearchHistory.objects.create(
            user=user,
            query=query
        )

        return "Saved"

    except Exception as exc:
        raise self.retry(exc=exc, countdown=5)