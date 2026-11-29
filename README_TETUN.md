# WEBSITE PORTOFOLIU PESSOÁL HO DJANGO NO DATABASE

## 1. Rekezitu
- Python 3.13
- Django 5.2
- MySQL/MariaDB (XAMPP)
- MySQL database: `db_portfolio`

## 2. Kria no ativa ambiente virtual (Windows CMD)
```bat
cd portfolio_django_final
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Kria database
1. Loke XAMPP Control Panel.
2. Aktiva MySQL.
3. Loke phpMyAdmin.
4. Kria database ho naran `db_portfolio`.
5. Hili charset/collation `utf8mb4_unicode_ci`.

## 4. Konfigura koneksaun
Edita `config/settings.py` no haree seksaun DATABASES.
Default:
- database: db_portfolio
- user: root
- password: blank
- host: localhost
- port: 3306

Se ita-nia MySQL iha password, muda `PASSWORD`.

## 5. Kria tabela no admin user
```bat
python manage.py makemigrations portfolio
python manage.py migrate
python manage.py createsuperuser
```
Hatama username, email (bele husik mamuk), no password.

## 6. Loke website
```bat
python manage.py runserver
```
Website: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/

## 7. Hatama kontéudu
Login ba `/admin/` ho superuser ne'ebé kria ona.
- Profile: kria perfil ida.
- Education: hatama edukasaun.
- Skill: hatama abilidade.
- Project: hatama projetu no fotografia.
- Experience: hatama esperiénsia (opsionál).
- Contact messages: haree mensajen husi visitante.

## 8. Foti fotografia
Iha admin, uza ImageField atu upload fotografia. Django rai ficheiru sira iha pasta `media/`.
La presiza tau fotografia diretamente iha HTML.

## 9. Ordem etapa ba demonstrasaun
1. Harii database `db_portfolio`.
2. Instala dependénsia Python.
3. Konfigura MySQL.
4. Halo migrations.
5. Kria superuser.
6. Hatama dadus iha Admin Dashboard.
7. Aktiva server.
8. Testa Home, About, Education, Skills, Projects, Experience no Contact.
9. Testa form Contact no konfirma mensajen iha admin.

Nota: Projeto ida-ne'e uza Django Admin tuir rekizitu trabalho. Admin la'ós website públiku; URL `/admin/` deit ba administradór.
