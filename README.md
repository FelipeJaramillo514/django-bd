# Proyecto Django

Este repositorio ya incluye la estructura inicial de un proyecto Django con:

- `manage.py`
- configuracion base en `config/`
- SQLite para desarrollo

## Puesta en marcha

1. Instala Python 3.12 o superior.
2. Crea un entorno virtual:

```powershell
py -m venv .venv
```

3. Activalo:

```powershell
.venv\Scripts\Activate.ps1
```

4. Instala dependencias:

```powershell
python -m pip install -r requirements.txt
```

5. Aplica migraciones:

```powershell
python manage.py migrate
```

6. Inicia el servidor:

```powershell
python manage.py runserver
```

## Notas

- El proyecto usa `TIME_ZONE = "America/Bogota"`.
- La base de datos por defecto es `db.sqlite3`.
- Antes de pasar a produccion, cambia `SECRET_KEY`, `DEBUG` y `ALLOWED_HOSTS`.

