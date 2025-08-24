# 🎬 PopcornHour — Checkpoint 3

Este checkpoint incluye:
- Landing page (usuarios no autenticados)
- Dashboard (usuarios autenticados)
- Login
- Sign up (registro)
- Capturas en `docs/checkpoint3/screenshots/`
- Grabación (mock) del flujo en `docs/checkpoint3/recording/recording.mp4`

## Cómo ejecutar localmente
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=run.py     # Windows PowerShell: $env:FLASK_APP="run.py"
flask run
```
Credenciales demo (se crean al vuelo en la primera ejecución):
- Usuario: **moderator@example.com**
- Password: **Password123**

**Notas**: Implementación educativa con SQLite y Bootstrap, roles básico `standard|moderator`.
