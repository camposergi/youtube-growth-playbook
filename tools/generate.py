#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate YouTube strategy files from a project description.

Usage (CLI):
    python tools/generate.py --repo NAME --problem TEXT --stack TEXT \
        --audience TEXT [--duration "2-3 min"] [--out DIR] [--force] [--shorts]

Usage (interactive):
    python tools/generate.py
"""

import argparse
import os
import re
import sys
from datetime import datetime

REQUIRED = ("repo", "problem", "stack", "audience")


def slugify(text):
    """Filesystem-safe slug; falls back to 'project-<timestamp>' if empty."""
    slug = re.sub(r"[^\w\s-]", "", (text or "").strip(), flags=re.UNICODE)
    slug = re.sub(r"[\s_]+", "-", slug).strip("-").lower()
    if not slug:
        slug = "project-{}".format(datetime.now().strftime("%Y%m%d%H%M%S"))
    if any(ord(c) > 127 for c in slug):
        print("Aviso: slug con caracteres no-ASCII: '{}'".format(slug))
    return slug


def is_short(ctx):
    if ctx.get("shorts"):
        return True
    d = (ctx.get("duration") or "").lower()
    return "short" in d or "60" in d


def ask(prompt, default=None):
    suffix = " [{}]".format(default) if default else ""
    val = input("{}{}: ".format(prompt, suffix)).strip()
    return val if val else (default or "")


def build_context(args):
    provided = [getattr(args, f) for f in REQUIRED]
    any_cli = any(v and str(v).strip() for v in provided)
    all_cli = all(v and str(v).strip() for v in provided)

    if any_cli and not all_cli:
        missing = [f for f in REQUIRED if not (getattr(args, f) or "").strip()]
        print("Error: faltan campos obligatorios: {}".format(", ".join(missing)))
        sys.exit(2)

    if not any_cli:
        print("=== YouTube Growth Playbook — Generador de estrategia ===\n")
        args.repo = ask("Nombre del repo (o URL)")
        args.problem = ask("Problema que resuelve")
        args.stack = ask("Stack tecnológico / lenguaje")
        args.audience = ask("Público objetivo")
        if args.shorts:
            args.duration = "Short (≤60s)"
        else:
            args.duration = ask("Duración del video (ej. 2-3 min / Short / 8-12 min)", "2-3 min")
        args.out = ask("Directorio de salida", "./output")

    if args.shorts and not args.duration:
        args.duration = "Short (≤60s)"
    args.duration = args.duration or "2-3 min"
    args.out = args.out or "./output"
    return args


def header(ctx):
    return (
        "# Estrategia YouTube — {repo}\n\n"
        "> Generado por `tools/generate.py` el {date}.\n\n"
        "## Datos del proyecto\n\n"
        "- **Repo:** {repo}\n"
        "- **Problema:** {problem}\n"
        "- **Stack:** {stack}\n"
        "- **Audiencia:** {audience}\n"
        "- **Duración:** {duration}\n"
        "- **Formato:** {fmt}\n\n"
    ).format(date=datetime.now().strftime("%Y-%m-%d"), fmt="Shorts (≤60s)" if ctx.get("shorts") else "Video largo", **ctx)


def gen_ideas(ctx):
    short = is_short(ctx)
    ps = ctx["problem_short"]
    if short:
        hook = ("Gancho en los primeros 3 segundos (visual + verbal, punchy). "
                "Sin capítulos. CTA en el primer comentario. Loop-friendly.")
        ideas = [
            ("Tutorial de búsqueda", "El atajo que te ahorra X min al día", "Captura búsquedas de alta intención."),
            ("Curiosidad / browse", "El truco de {stack} que nadie te cuenta", "Patrón resultado extremo + cómo."),
            ("Error común", "Deja de hacer {ps} (y qué hacer en su lugar)", "Controversia suave, genera comentarios."),
            ("Resultado cuantificado", "X líneas que reemplazan Y", "Promesa medible, alto shareability."),
            ("Meme / identidad", "Si haces esto, eres junior (y está bien)", "Identidad + humor, genera debate."),
        ]
    else:
        hook = "Gancho en los primeros 15 segundos (visual + verbal). Puntos de retención cada 60-90s."
        ideas = [
            ("Tutorial de búsqueda", "Cómo resolver {ps} paso a paso", "Captura búsquedas de alta intención."),
            ("Curiosidad / browse", "El método que nadie te cuenta para {ps}", "Patrón resultado extremo + cómo."),
            ("Error común", "El error que comete todo el mundo con {ps} (y cómo evitarlo)", "Valida dolor, retiene hasta la solución."),
            ("Resultado cuantificado", "Resultados medibles con {stack} en {duration}", "Promesa medible + cómo lo hice."),
            ("Meme / identidad", "Para vagos: {ps} sin complicarse", "Identidad + humor, shareable."),
        ]

    out = [header(ctx)]
    out.append("## Reglas de Shorts aplicadas\n\n" if short else "## Nota de formato\n\n")
    out.append(hook + "\n\n")
    if short:
        out.append("- Sin capítulos (YouTube Shorts no los muestra).\n")
        out.append("- CTA en el primer comentario (no en el video ni en la descripción).\n")
        out.append("- Loop-friendly: el final conecta con el inicio.\n")
        out.append("- Un solo tip/idea por video.\n\n")
    out.append("## 5 ideas de video (búsqueda + recomendación)\n\n")
    for i, (cat, t, why) in enumerate(ideas, 1):
        title = t.format(stack=ctx["stack"], ps=ps, duration=ctx["duration"])
        out.append("### Idea {} — {}\n".format(i, cat))
        out.append("- **Título tentativo:** {}\n".format(title))
        out.append("- **Gancho (0-3s):** [Escribe aquí el gancho visual + verbal de 3 segundos, punchy]\n" if short else
                   "- **Gancho (0-15s):** [Escribe aquí el gancho visual + verbal de 15 segundos]\n")
        out.append("- **Por qué funciona:** {}\n\n".format(why))
    out.append("---\n\n## Checklist de ideas\n\n")
    out.append("- [ ] Idea validada (búsqueda + browse)\n")
    out.append("- [ ] Gancho de 3s definido (visual + verbal, punchy)\n" if short else
               "- [ ] Gancho de 15s definido (visual + verbal)\n")
    return "".join(out)


def gen_guion(ctx):
    short = is_short(ctx)
    if short:
        rows = [
            ("0:00-0:03", "Gancho (3s)", "Visual punchy + frase corta. Promesa clara.", "—"),
            ("0:03-0:10", "Problema", "Valida el dolor en una frase.", "@0:03"),
            ("0:10-0:30", "Demo (el tip)", "Muestra el tip. Cortes cada 2-3s. Subtítulos quemados.", "@0:10"),
            ("0:30-0:40", "Bonus/truco", "\"Y un bonus: también funciona en...\"", "@0:30"),
            ("0:40-0:45", "Loop", "El final conecta con el inicio (repite el gancho).", "@0:40"),
            ("0:45-0:60", "CTA (comentario)", "No en el video. Primer comentario con enlace.", "—"),
        ]
    else:
        s = ctx["stack"]
        rows = [
            ("0:00-0:15", "Gancho visual/verbal", "Pantalla dividida o resultado final. Promesa clara en 15s.", "—"),
            ("0:15-0:45", "Problema + promesa", "Valida el dolor + presenta la solución ({}).".format(s), "—"),
            ("0:45-1:15", "Demo 1", "Instalación / setup en vivo.", "@1:00"),
            ("1:15-1:45", "Demo 2", "Uso práctico del código/repo.", "@1:30"),
            ("1:45-2:15", "Demo 3", "Resultado final + truco/bonus.", "@2:00"),
            ("2:15-2:40", "Error común", "El error típico y cómo evitarlo.", "@2:30"),
            ("2:40-2:55", "CTA", "Repo en la descripción + suscripción + comentario.", "—"),
        ]

    out = [header(ctx)]
    dur_label = "Shorts (≤60s)" if short else ctx["duration"]
    out.append("## Guion estructurado ({})\n\n".format(dur_label))
    out.append("| Tiempo | Sección | Contenido (verbal + visual) | Retención |\n|---|---|---|---|\n")
    for t, sec, cont, ret in rows:
        out.append("| {} | {} | {} | {} |\n".format(t, sec, cont, ret))
    out.append("\n## Notas de producción\n\n")
    if short:
        out.append("- Formato vertical 9:16 (1080×1920).\n")
        out.append("- Subtítulos quemados obligatorios (mayoría ve sin sonido).\n")
        out.append("- Cortes cada 2-3 segundos.\n")
        out.append("- Sin capítulos (YouTube Shorts no los muestra).\n")
        out.append("- CTA en el primer comentario, no en la descripción ni en el video.\n")
        out.append("- Loop-friendly: el último segundo conecta con el primero.\n")
        out.append("- Un solo tip por video. No intentes cubrir todo.\n")
        out.append("- Texto en pantalla grande y legible en móvil.\n")
    else:
        out.append("- Cortes cada 3-5 segundos en la demo para evitar aburrimiento.\n")
        out.append("- Subtítulos quemados (audiencia móvil).\n")
        out.append("- Música de fondo con ducking bajo la voz.\n")
        out.append("- End screen con botón de suscripción + enlace al repo.\n")
        out.append("- Disclaimer visible sobre Términos de Servicio si aplica.\n")
    return "".join(out)


def gen_titulos(ctx):
    short = is_short(ctx)
    ps = ctx["problem_short"]
    if short:
        titles = [
            "El atajo que te ahorra X min al día",
            "El truco de {stack} que nadie te cuenta",
            "{ps} en un comando",
            "Para vagos: {ps}",
            "Resultado real con {stack} (repo gratis)",
        ]
    else:
        titles = [
            "{ps}: guía completa con {stack}",
            "De cero a resultado con {stack} (paso a paso)",
            "El error que arruina tu {ps} (y fix)",
            "{ps} en {duration} (sin complicarse)",
            "El truco para {ps} (repo gratis)",
        ]

    out = [header(ctx)]
    out.append("## 5 opciones de título (≤60 caracteres)\n\n")
    out.append("| # | Título | Caracteres |\n|---|---|---|\n")
    for i, t in enumerate(titles, 1):
        title = t.format(repo=ctx["repo"], stack=ctx["stack"], ps=ps, duration=ctx["duration"])[:60]
        out.append("| {} | {} | {} |\n".format(i, title, len(title)))
    if short:
        out.append("\n> En Shorts, el título aparece sobre el video. Mantener corto y directo.\n")
    out.append("\n## 3 conceptos de miniatura (texto 2-4 palabras + elemento visual)\n\n")
    if short:
        out.append("En Shorts, la miniatura es el **primer frame del video** (no se sube por separado).\n\n")
        out.append("1. **\"[2-4 PALABRAS]\"** — Texto grande en pantalla + código o elemento visual. Alto contraste. Legible en móvil.\n")
        out.append("2. **\"[2-4 PALABRAS]\"** — Cara del creador con expresión + texto overlay. Fondo sólido.\n")
        out.append("3. **\"[2-4 PALABRAS]\"** — Resultado antes/después en split vertical. Texto bold.\n")
        out.append("\n> Tip: el primer frame debe ser llamativo porque es la miniatura automática.\n")
    else:
        out.append("1. **\"[2-4 PALABRAS]\"** — [Describe el elemento visual principal]. Alto contraste.\n")
        out.append("2. **\"[2-4 PALABRAS]\"** — [Describe el elemento visual principal]. Fondo degradado.\n")
        out.append("3. **\"[2-4 PALABRAS]\"** — [Describe el elemento visual principal]. Logo GitHub + play.\n")
        out.append("\n> Recuerda: texto de miniatura de 2-4 palabras, alto contraste, legible en móvil.\n")
    return "".join(out)


def gen_seo(ctx):
    short = is_short(ctx)
    if short:
        chapters = "Sin capítulos (YouTube Shorts no los muestra)."
    else:
        chapters = ("0:00 Gancho en 15 segundos\n0:15 Problema + promesa\n0:45 Demo 1\n1:15 Demo 2\n"
                    "1:45 Demo 3\n2:15 Resultado + truco\n2:40 Error común\n2:55 CTA y repo")

    out = [header(ctx)]
    out.append("## Descripción SEO (lista para copiar/pegar)\n\n``\`\n")
    if short:
        out.append("[Emoji] [Tip en una frase]. #Shorts #nicho1 #nicho2\n\n")
        out.append("🔗 Más tips y código: [enlace al repo]\n\n")
        out.append("💬 ¿Qué tip quieres ver mañana? (primer comentario)\n")
    else:
        out.append("[Emoji] [Frase de valor en una línea].\n\n")
        out.append("🔗 Repositorio:\n{}\n\n".format(ctx["repo"]))
        out.append("📦 Stack: {}\n\n".format(ctx["stack"]))
        out.append("⏱️ Capítulos:\n{}\n\n".format(chapters))
        out.append("🎯 ¿Para quién? {}\n\n".format(ctx["audience"]))
        out.append("💬 Cuéntame en los comentarios: [pregunta para engagement].\n\n")
        out.append("👍 Suscríbete: cada semana un recurso nuevo.\n")
        out.append("🔔 Activa la campanita.\n\n")
        out.append("#hashtag1 #hashtag2 #hashtag3\n")
    out.append("``\`\n\n")
    if short:
        out.append("## Notas para Shorts\n\n")
        out.append("- Sin capítulos (YouTube Shorts no los muestra).\n")
        out.append("- CTA en el primer comentario, no en la descripción.\n")
        out.append("- Hashtags: incluir #Shorts siempre. Añadir 2-3 hashtags de nicho.\n")
        out.append("- Descripción corta: 1-2 líneas + enlace + hashtags.\n")
        out.append("- El enlace al repo va en la descripción (no clickeable en Shorts app, pero sí en web).\n\n")
    out.append("## Palabras clave objetivo\n\n[lista de 10-15 keywords separadas por coma]\n")
    return "".join(out)


def confirm_overwrite(existing, force):
    if not existing:
        return True
    print("Aviso: los siguientes archivos ya existen:")
    for f in existing:
        print("  - {}".format(f))
    if force:
        return True
    try:
        ans = input("¿Sobrescribir? (s/N): ").strip().lower()
    except EOFError:
        return False
    return ans in ("s", "si", "y", "yes")


def main():
    p = argparse.ArgumentParser(description="Genera estrategia YouTube desde datos de proyecto.")
    p.add_argument("--repo")
    p.add_argument("--problem")
    p.add_argument("--stack")
    p.add_argument("--audience")
    p.add_argument("--duration", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--force", action="store_true", help="Sobrescribir sin confirmar")
    p.add_argument("--shorts", action="store_true", help="Generar formato Shorts (≤60s)")
    args = p.parse_args()

    args = build_context(args)
    ctx = {
        "repo": args.repo,
        "problem": args.problem,
        "stack": args.stack,
        "audience": args.audience,
        "duration": args.duration,
        "problem_short": args.problem.split(".")[0][:40],
        "shorts": args.shorts,
    }

    slug = slugify(ctx["repo"].split("/")[-1] if "/" in ctx["repo"] else ctx["repo"])
    out_dir = args.out
    dirs = {k: os.path.join(out_dir, k) for k in ("ideas", "guiones", "titulos", "seo")}
    for d in dirs.values():
        os.makedirs(d, exist_ok=True)

    planned = [
        (os.path.join(dirs["ideas"], slug + ".md"), gen_ideas(ctx)),
        (os.path.join(dirs["guiones"], slug + ".md"), gen_guion(ctx)),
        (os.path.join(dirs["titulos"], slug + ".md"), gen_titulos(ctx)),
        (os.path.join(dirs["seo"], slug + ".md"), gen_seo(ctx)),
    ]

    existing = [path for path, _ in planned if os.path.exists(path)]
    if not confirm_overwrite(existing, args.force):
        print("Cancelado. No se sobrescribió ningún archivo.")
        sys.exit(0)

    for path, content in planned:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Creado: {}".format(path))

    print("\nListo. Revisa y completa las secciones marcadas con [ ].")
    print("Directorio de salida: {}".format(os.path.abspath(out_dir)))


if __name__ == "__main__":
    main()
