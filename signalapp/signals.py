# signals.py
import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Book

@receiver(post_save, sender=Book)
def sync_test(sender, instance, **kwargs):
    print("Signal start")
    time.sleep(3)
    print("Signal end")


import threading
print("Signal thread:", threading.get_ident())
