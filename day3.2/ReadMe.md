pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser

python manage.py shell

inside the shell  :
(
from chat.models import ChatRoom

ChatRoom.objects.create(name="Shonen Lobby")
ChatRoom.objects.create(name="Villain Support Group")
ChatRoom.objects.create(name="Power Scaling Court")
)

python manage.py loaddata rooms.json
python manage.py runserver