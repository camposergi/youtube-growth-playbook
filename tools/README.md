# Tools

## `generate.py`

Genera los 4 archivos de estrategia (ideas, guion, títulos, SEO) a partir de los datos de un proyecto.

### Uso (CLI)

```bash
python tools/generate.py \
  --repo "sergiokenowy/mi-proyecto" \
  --problem "Descripción del problema que resuelve" \
  --stack "Python, FastAPI, PostgreSQL" \
  --audience "Desarrolladores backend" \
  --duration "2-3 min" \
  --out ./output
```

### Uso (interactivo)

```bash
python tools/generate.py
```

Te pedirá los datos uno por uno.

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
- `2-3 min`, `8-12 min`, etc. → estructura de video largo (2-3 min por defecto)
