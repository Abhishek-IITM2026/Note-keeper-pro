
from celery import Celery

celery = Celery(
    'tasks',
    broker='redis://localhost:6379/0'
)

@celery.task
def reminder():
    print('Daily Notes Reminder Executed')
