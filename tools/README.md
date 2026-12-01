# Tools

## `generate.py`

Genera los 4 archivos de estrategia (ideas, guion, títulos, SEO) a partir de los datos de un proyecto.

### Uso (CLI)

```bash
# Video largo (2-3 min+)
python tools/generate.py \
  --repo "sergiokenowy/mi-proyecto" \
  --problem "Descripción del problema que resuelve" \
  --stack "Python, FastAPI, PostgreSQL" \
  --audience "Desarrolladores backend" \
  --duration "2-3 min" \
  --out ./output

# Shorts (≤60s)
python tools/generate.py \
  --repo "sergiokenowy/mi-shorts" \
  --problem "Tip rápido de programación" \
  --stack "Python" \
  --audience "Desarrolladores junior" \
  --shorts \
  --out ./output
```

### Argumentos

| Argumento | Obligatorio (CLI) | Descripción |
|---|---|---|
| `--repo` | Sí | Nombre o URL del repo |
| `--problem` | Sí | Problema que resuelve |
| `--stack` | Sí | Stack tecnológico / lenguaje |
| `--audience` | Sí | Público objetivo |
| `--duration` | No | Duración (default: 2-3 min). "Short" o "60" → formato Shorts |
| `--out` | No | Directorio de salida (default: ./output) |
| `--force` | No | Sobrescribir archivos existentes sin confirmar |
| `--shorts` | No | Generar formato Shorts (≤60s): gancho 3s, sin capítulos, CTA en comentario, loop-friendly |

### Validación

- En modo CLI (cuando se proporciona al menos uno de los 4 campos obligatorios), **todos** deben estar presentes; de lo contrario se muestra un error y se sale.
- Si el slug resultante está vacío o contiene solo caracteres no latinos, se usa un fallback `project-<timestamp>`.
- Si los archivos de salida ya existen, se muestra una lista y se pide confirmación (s/N) antes de sobrescribir, a menos que se use `--force`.

### Uso (interactivo)

```bash
python tools/generate.py
```

Te pedirá los datos uno por uno. Si usas `--shorts`, se omite la pregunta de duración.

### Salida

Crea 4 archivos en `--out`:

```
output/
├── ideas/<slug>.md
├── guiones/<slug>.md
├── titulos/<slug>.md
└── seo/<slug>.md
```

Los archivos siguen la estructura del playbook y tienen secciones marcadas con `[ ]` para completar las partes creativas (ganchos, miniaturas, keywords).

### Duraciones soportadas

- `Short` o cualquier texto con "60" → estructura de Shorts (≤60s)
- `--shorts` → fuerza formato Shorts (≤60s)
- `2-3 min`, `8-12 min`, etc. → estructura de video largo (2-3 min por defecto)
