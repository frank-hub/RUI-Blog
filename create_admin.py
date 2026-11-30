import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from django.contrib.auth import get_user_model

User = get_user_model()
if not User.objects.filter(username="fkipruto").exists():
    User.objects.create_superuser("fkipruto", "frank@ruiinternet.co.ke", "Frank@2019!")
    print("Superuser created")
else:
    print("Already exists")