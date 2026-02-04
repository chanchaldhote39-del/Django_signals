from django.urls import path
from .views import (
    sync_test,
    thread_test,
    transaction_test
)

urlpatterns = [
    path("sync-test/", sync_test),               # Q1
    path("thread-test/", thread_test),           # Q2
    path("transaction-test/", transaction_test) # Q3
]
