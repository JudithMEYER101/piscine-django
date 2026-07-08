
Setup:

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures.json
python manage.py runserver

This project requires GNU gettext to generate and compile translations.
Ubuntu/Debian:
sudo apt install gettext

For the last exercise : 
python3 manage.py test