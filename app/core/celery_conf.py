from celery import Celery
from core.config import Setting
import time
import datetime

celery_app = Celery("worker",broker=Setting.CELERY_BROKER_URL,backend=Setting.CELERY_BACKEND_URL)

celery_app.conf.update(
    broker_connection_retry_on_startup=True,
    timezone = "UTC",
    beat_schedule={
        "print-hello-every-minute":{
            "task":"core.celery_conf.print_hello",
            "schedule":60
        }
    }
)

@celery_app.task
def add_number(x,y):
    time.sleep(10)
    return x+y


@celery_app.task
def print_hello():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Hello! Current time : {now}")
