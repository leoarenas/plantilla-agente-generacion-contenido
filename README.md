# Plantilla de Agente de Generacion de Contenido

Este repo queda preparado como plantilla para clonar en otra PC y dejar funcionando un agente de contenido dentro de Codex.

## Que incluye

- `skills/content-engine/`: skill reutilizable del agente.
- `content-engine-runtime/`: brief, config local y runtime de trabajo.
- `install-agent.ps1`: instalacion inicial en Windows/PowerShell.
- `scripts/verify_template.py`: chequeo rapido de estructura.

## Requisitos en la otra PC

- Windows con PowerShell
- Python 3.11 o superior
- Codex instalado si lo vas a usar dentro de Codex

## Instalacion rapida

Desde la raiz del repo:

```powershell
powershell -ExecutionPolicy Bypass -File .\install-agent.ps1
```

Eso hace lo siguiente:

- valida Python
- crea la estructura local del runtime si falta
- genera `content-engine-runtime/config/.env` si no existe
- verifica que la plantilla haya quedado lista

## Empezar con una empresa nueva desde cero

Si queres reutilizar este repo para otra empresa y arrancar limpio:

```powershell
powershell -ExecutionPolicy Bypass -File .\reset-for-new-company.ps1
```

Ese script:

- borra corridas previas dentro de `content-engine-runtime/runs`
- limpia borradores de publicacion
- vuelve a copiar los briefs vacios desde las plantillas
- deja el runtime listo para configurar una marca nueva

## Configuracion minima

1. Editar `content-engine-runtime/briefs/brand-brief.yaml`
2. Si preferis un formulario mas guiado, completar `content-engine-runtime/briefs/brand-brief-formulario-es.yaml`
3. Cargar claves en `content-engine-runtime/config/.env` solo si vas a publicar o usar servicios externos

Variables disponibles:

- `FAL_KEY`
- `GROQ_API_KEY`
- `UPLOAD_POST_API_KEY`
- `UPLOAD_POST_PROFILE`
- `UPLOAD_POST_INSTAGRAM_PROFILE`
- `UPLOAD_POST_LINKEDIN_PROFILE`
- `UPLOAD_POST_LINKEDIN_PAGE_ID`

## Uso base

Crear una corrida nueva:

```powershell
python .\skills\content-engine\scripts\new_run.py --workspace . --slug "mi-tema"
```

Publicar una corrida existente:

```powershell
python .\skills\content-engine\scripts\publish_upload_post.py --workspace . --run "20260526-101500-mi-tema" --platform linkedin
```

## Recomendado antes de llevarlo a otra PC

- No subir `content-engine-runtime/config/.env`
- No subir salidas temporales ni `__pycache__`
- Dejar el brief como plantilla si el repo va a reutilizarse para varias marcas
- Ejecutar `reset-for-new-company.ps1` si hubo pruebas o corridas previas
