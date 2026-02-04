import threading
from django.http import HttpResponse
from django.db import transaction
from .models import Book



# Q1: Are signals synchronous?

def sync_test(request):
    print("VIEW START")
    Book.objects.create(title="Sync Test Book")
    print("VIEW END")
    return HttpResponse("Check console: Signals are synchronous")



# Q2: Same thread or not?

def thread_test(request):
    print("VIEW thread ID:", threading.get_ident())
    Book.objects.create(title="Thread Test Book")
    return HttpResponse(" Same thread ID proves same thread")



# Q3: Same DB transaction?

def transaction_test(request):
    try:
        with transaction.atomic():
            Book.objects.create(title="Rollback Test")
            raise Exception("Force rollback")
    except Exception as e:
        print("Exception raised:", e)

    count = Book.objects.filter(title="Rollback Test").count()
    print("Books count after rollback:", count)

    return HttpResponse(
        f"Transaction test done. Books count after rollback = {count}"
    )
