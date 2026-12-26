import os
import socket

from celery import Celery

REDIS_URL = os.getenv("REDIS_URL", "redis://127.0.0.1:6379/0")

celery_app = Celery("tasks", broker=REDIS_URL, backend=REDIS_URL)
celery_app.conf.update(task_acks_late=True, result_expires=3600)
# Tambahan untuk tanpa Docker: tugas dari worker yang mati cepat diserahkan ulang
celery_app.conf.broker_transport_options = {"visibility_timeout": 30}


def hitung_prima(n):
    """Hitung banyaknya bilangan prima < n (cara sederhana, sengaja berat)."""
    jumlah = 0
    for angka in range(2, n):
        if all(angka % i for i in range(2, int(angka ** 0.5) + 1)):
            jumlah += 1
    return jumlah


@celery_app.task
def prima_task(n):
    # PID ditambahkan agar tiap worker bisa dibedakan
    return {"prima": hitung_prima(n),
            "worker": f"{socket.gethostname()}-{os.getpid()}"}
