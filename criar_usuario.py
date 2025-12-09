import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django1.settings")
django.setup()

from django.contrib.auth.models import User

# --- SEUS DADOS AQUI ---
NOME = "Teixeira"
SENHA = "Prepimare10"
EMAIL = ""
# -----------------------


if User.objects.filter(username=NOME).exists():
    print(f"O usuário '{NOME}' já existe. Nada a fazer.")
else:
    User.objects.create_superuser(username=NOME, email=EMAIL, password=SENHA)
    print(f"SUCESSO: Usuário '{NOME}' criado!")