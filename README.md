# YouTube Growth Playbook 🎬

Playbook práctico para crecer en YouTube: estrategias de contenido, guiones, SEO, miniaturas, títulos y automatización para creadores y marketers.

> Repositorio creado como base de trabajo para estrategias de crecimiento en YouTube. Idioma: español.

## 📂 Contenido

- `ideas/` — Ideas de video enfocadas en búsqueda y recomendación.
- `guiones/` — Guiones estructurados con gancho, demo, puntos de retención y CTA.
- `titulos/` — Opciones de títulos (≤60 caracteres) y conceptos de miniatura.
- `seo/` — Descripciones SEO con palabras clave, capítulos y enlaces.
- `templates/` — Plantillas reutilizables para nuevos proyectos (video largo + Shorts).
- `tools/` — Scripts para automatizar la generación de estrategias.

## 🛠️ Herramienta: generador de estrategias

El script `tools/generate.py` genera los 4 archivos de estrategia (ideas, guion, títulos, SEO) a partir de los datos de un proyecto:

```bash
python tools/generate.py \
  --repo "sergiokenowy/mi-proyecto" \
  --problem "Descripción del problema que resuelve" \
  --stack "Python, FastAPI, PostgreSQL" \
  --audience "Desarrolladores backend" \
  --duration "2-3 min" \
  --out ./output
```

Modo interactivo (sin argumentos): `python tools/generate.py`. Ver [`tools/README.md`](tools/README.md) para más detalles.

## 📚 Ejemplos incluidos

Tres casos completos (ideas + guion + títulos/miniaturas + descripción SEO) para que el playbook tenga variedad de nichos y formatos:

1. **9Proxy (marketing/infraestructura)** — Proxies residenciales para campañas de YouTube: evitar bloqueos, sesiones de 3-7h, geo-targeting, optimización de presupuesto.
   - [`ideas/ejemplo-9proxy.md`](ideas/ejemplo-9proxy.md) · [`guiones/ejemplo-9proxy.md`](guiones/ejemplo-9proxy.md) · [`titulos/ejemplo-9proxy.md`](titulos/ejemplo-9proxy.md) · [`seo/ejemplo-9proxy.md`](seo/ejemplo-9proxy.md)

2. **AnimadorExpress (software)** — Tool en Python que convierte un guion en YAML en un MP4 animado con voz y música (FFmpeg, Pillow, edge-tts, MoviePy).
   - [`ideas/ejemplo-animador-express.md`](ideas/ejemplo-animador-express.md) · [`guiones/ejemplo-animador-express.md`](guiones/ejemplo-animador-express.md) · [`titulos/ejemplo-animador-express.md`](titulos/ejemplo-animador-express.md) · [`seo/ejemplo-animador-express.md`](seo/ejemplo-animador-express.md)

3. **DevTips60 (Shorts ≤60s)** — Canal de tips de programación en 60 segundos: gancho en 3s, sin capítulos, CTA en primer comentario, loop-friendly.
   - [`ideas/ejemplo-shorts.md`](ideas/ejemplo-shorts.md) · [`guiones/ejemplo-shorts.md`](guiones/ejemplo-shorts.md) · [`titulos/ejemplo-shorts.md`](titulos/ejemplo-shorts.md) · [`seo/ejemplo-shorts.md`](seo/ejemplo-shorts.md)

## 🧩 Plantillas disponibles

- [`templates/plantilla-estrategia.md`](templates/plantilla-estrategia.md) — Plantilla para video largo (2-3 min+).
- [`templates/plantilla-shorts.md`](templates/plantilla-shorts.md) — Plantilla para Shorts (≤60s): gancho 3s, sin capítulos, CTA en comentario, loop.

### Cómo usar una plantilla

1. Copia la plantilla a una carpeta nueva (ej. `ideas/mi-proyecto.md`).
2. Rellena los datos del proyecto: nombre/URL del repo, problema, stack, audiencia y duración.
3. Completa cada sección siguiendo la estructura de los ejemplos.
4. Adapta el tono y los detalles al nicho real.

## 🚀 Cómo usar este repo

1. Clona el repositorio:
   ```bash
   git clone https://github.com/camposergi/youtube-growth-playbook.git
   ```
2. Elige una idea de `ideas/` (o crea la tuya con una plantilla o el generador) y adapta el guion de `guiones/`.
3. Genera títulos y miniaturas desde `titulos/`.
4. Copia la descripción SEO de `seo/` y personaliza los enlaces.
5. Publica, mide y itera.

## 🧠 Principios de crecimiento

- **Búsqueda + recomendación:** cada video debe capturar intención de búsqueda Y funcionar en el feed (browse).
- **Gancho en los primeros 15 segundos (video largo) / 3 segundos (Shorts):** visual + verbal, promesa clara.
- **Puntos de retención cada 60–90 s:** reenganchar con resultados, trucos o bonus.
- **CTA hacia el repositorio:** cada video cierra invitando a clonar/usar el repo.
- **SEO on-page:** título ≤60 caracteres, descripción con capítulos (solo video largo), tags y enlaces.

## 📋 Checklist por video

- [ ] Idea validada (búsqueda + browse)
- [ ] Gancho definido (15s video largo / 3s Shorts)
- [ ] Guion con puntos de retención cada 60–90 s (solo video largo)
- [ ] CTA al repositorio
- [ ] 5 títulos (≤60 chars)
- [ ] 3 conceptos de miniatura (2–4 palabras + visual)
- [ ] Descripción SEO con capítulos y keywords (solo video largo)
- [ ] Subtítulos quemados
- [ ] Música con ducking
- [ ] End screen con suscripción + enlace (solo video largo)
- [ ] Loop-friendly (solo Shorts)
- [ ] CTA en primer comentario (solo Shorts)

## 🤝 Contribuir

1. Haz fork del repo.
2. Crea una rama: `git checkout -b feature/nueva-estrategia`.
3. Commit: `git commit -m "feat: añade estrategia para X"`.
4. Abre un Pull Request.

## 📄 Licencia

MIT — ver [LICENSE](LICENSE).

---

_Hecho con ❤️ para creadores en español._
