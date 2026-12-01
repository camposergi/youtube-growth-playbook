#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate YouTube strategy files from a project description.

Usage (CLI):
    python tools/generate.py --repo "name" --problem "..." --stack "..." \
        --audience "..." --duration "2-3 min" --out ./output [--force]

Usage (interactive):
    python tools/generate.py
"""

import argparse
import os
import re
import sys
from datetime import datetime


REQUIRED_FIELDS = ("repo", "problem", "stack", "audience")


def slugify(text):
    """Return a filesystem-safe slug. Falls back to 'project-<timestamp>' if empty."""
    text = (text or "").strip()
    slug = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug).strip("-").lower()
    if not slug:
        slug = "project-{}".format(datetime.now().strftime("%Y%m%d%H%M%S"))
    if any(ord(c) > 127 for c in slug):
        print("Aviso: el slug contiene caracteres no-ASCII ('{}'). "
              "Considera usar un nombre ASCII para el repo.".format(slug))
    return slug


def parse_duration(duration):
    d = (duration or "").lower().strip()
    if "short" in d or "60" in d:
        return "short"
    return "longform"


def is_short(duration):
    return parse_duration(duration) == "short"


def ask(prompt, default=None):
    suffix = " [{}]".format(default) if default else ""
    val = input("{}{}: ".format(prompt, suffix)).strip()
    return val if val else (default or "")


def build_context(args):
    provided = [getattr(args, f) for f in REQUIRED_FIELDS]
    any_provided = any(v is not None and str(v).strip() != "" for v in provided)
    all_provided = all(v is not None and str(v).strip() != "" for v in provided)

    if any_provided and not all_provided:
        missing = [f for f in REQUIRED_FIELDS
                   if getattr(args, f) is None or str(getattr(args, f)).strip() == ""]
        print("Error: modo CLI detectado pero faltan campos obligatorios: {}".format(", ".join(missing)))
        print("Proporciona los cuatro: --repo, --problem, --stack, --audience")
        sys.exit(2)

    if not any_provided:
        print("=== YouTube Growth Playbook — Generador de estrategia ===\n")
        args.repo = ask("Nombre del repo (o URL)")
        args.problem = ask("Problema que resuelve")
        args.stack = ask("Stack tecnológico / lenguaje")
        args.audience = ask("Público objetivo")
        args.duration = ask("Duración del video (ej. 2-3 min / Short / 8-12 min)", "2-3 min")
        args.out = ask("Directorio de salida", "./output")
    return args


def title_block(ctx):
    return (
        "# Estrategia YouTube — {repo}\n\n"
        "> Generado por `tools/generate.py` el {date}.\n\n"
        "## Datos del proyecto\n\n"
        "- **Repo:** {repo}\n"
        "- **Problema:** {problem}\n"
        "- **Stack:** {stack}\n"
        "- **Audiencia:** {audience}\n"
        "- **Duración:** {duration}\n\n"
    ).format(
        repo=ctx["repo"],
        date=datetime.now().strftime("%Y-%m-%d"),
        problem=ctx["problem"],
        stack=ctx["stack"],
        audience=ctx["audience"],
        duration=ctx["duration"],
    )


def gen_ideas(ctx):
    short = is_short(ctx["duration"])
    problem_short = ctx["problem"].split(".")[0][:60]
    if short:
        hook_note = "Gancho en los primeros 3 segundos. Sin capítulos. CTA en el primer comentario."
        ideas = [
            ("Tutorial de búsqueda", "Cómo hacer X en 60 segundos con {stack}", "Captura búsquedas de alta intención."),
            ("Curiosidad / browse", "El truco de {stack} que nadie te cuenta", "Patrón resultado extremo + cómo."),
            ("Error común", "El error que arruina tu {problem_short} (y cómo evitarlo)", "Valida dolor, retiene hasta la solución."),
            ("Resultado cuantificado", "X resultados en Y minutos con {stack}", "Promesa medible + cómo lo hice."),
            ("Meme / identidad", "Para vagos: {problem_short} en un comando", "Identidad + humor, shareable."),
        ]
    else:
        hook_note = "Gancho en los primeros 15 segundos (visual + verbal). Puntos de retención cada 60-90s."
        ideas = [
            ("Tutorial de búsqueda", "Cómo resolver {problem_short} paso a paso", "Captura búsquedas de alta intención."),
            ("Curiosidad / browse", "El método que nadie te cuenta para {problem_short}", "Patrón resultado extremo + cómo."),
            ("Error común", "El error que comete todo el mundo con {problem_short} (y cómo evitarlo)", "Valida dolor, retiene hasta la solución."),
            ("Resultado cuantificado", "Resultados medibles con {stack} en {duration}", "Promesa medible + cómo lo hice."),
            ("Meme / identidad", "Para vagos: {problem_short} sin complicarse", "Identidad + humor, shareable."),
        ]

    lines = [title_block(ctx)]
    lines.append("## Nota de formato\n\n{}\n\n".format(hook_note))
    lines.append("## 5 ideas de video (búsqueda + recomendación)\n\n")
    for i, (cat, t, why) in enumerate(ideas, 1):
        title = t.format(stack=ctx["stack"], problem_short=problem_short, duration=ctx["duration"])
        lines.append("### Idea {} — {}\n".format(i, cat))
        lines.append("- **Título tentativo:** {}\n".format(title))
        lines.append("- **Gancho (0-15s):** [Escribe aquí el gancho visual + verbal de 15 segundos]\n")
        lines.append("- **Por qué funciona:** {}\n\n".format(why))
    lines.append("---\n\n")
    lines.append("## Checklist de ideas\n\n")
    lines.append("- [ ] Idea validada (búsqueda + browse)\n")
    lines.append("- [ ] Gancho de 15s definido (visual + verbal)\n")
    return "".join(lines)


def gen_guion(ctx):
    short = is_short(ctx["duration"])
    if short:
        rows = [
            ("0:00-0:03", "Gancho", "Gancho visual+verbal en 3s. Promesa clara.", "—"),
            ("0:03-0:20", "Problema", "Valida el dolor del espectador en una frase.", "—"),
            ("0:20-0:40", "Demo", "Muestra el resultado final primero (show, don't tell).", "@0:20"),
            ("0:40-0:55", "Paso clave", "El único paso que importa, explicado rápido.", "@0:40"),
            ("0:55-1:00", "CTA", "Suscríbete + enlace al repo en el primer comentario.", "—"),
        ]
    else:
        rows = [
            ("0:00-0:15", "Gancho visual/verbal", "Pantalla dividida o resultado final. Promesa clara en 15s.", "—"),
            ("0:15-0:45", "Problema + promesa", "Valida el dolor + presenta la solución ({}).".format(ctx["stack"]), "—"),
            ("0:45-1:15", "Demo 1", "Instalación / setup en vivo.", "@1:00"),
            ("1:15-1:45", "Demo 2", "Uso práctico del código/repo.", "@1:30"),
            ("1:45-2:15", "Demo 3", "Resultado final + truco/bonus.", "@2:00"),
            ("2:15-2:40", "Error común", "El error típico y cómo evitarlo.", "@2:30"),
            ("2:40-2:55", "CTA", "Repo en la descripción + suscripción + comentario.", "—"),
        ]

    lines = [title_block(ctx)]
    lines.append("## Guion estructurado ({})\n\n".format(ctx["duration"]))
    lines.append("| Tiempo | Sección | Contenido (verbal + visual) | Retención |\n")
    lines.append("|---|---|---|---|\n")
    for t, sec, cont, ret in rows:
        lines.append("| {} | {} | {} | {} |\n".format(t, sec, cont, ret))
    lines.append("\n## Notas de producción\n\n")
    lines.append("- Cortes cada 3-5 segundos en la demo para evitar aburrimiento.\n")
    lines.append("- Subtítulos quemados (audiencia móvil).\n")
    lines.append("- Música de fondo con ducking bajo la voz.\n")
    lines.append("- End screen con botón de suscripción + enlace al repo.\n")
    if not short:
        lines.append("- Disclaimer visible sobre Términos de Servicio si aplica.\n")
    return "".join(lines)


def gen_titulos(ctx):
    short = is_short(ctx["duration"])
    problem_short = ctx["problem"].split(".")[0][:40]
    if short:
        titles = [
            "{repo} en 60 segundos",
            "El truco de {stack} que nadie te cuenta",
            "{problem_short} en un comando",
            "Para vagos: {problem_short}",
            "Resultado real con {stack} (repo gratis)",
        ]
    else:
        titles = [
            "{problem_short}: guía completa con {stack}",
            "De cero a resultado con {stack} (paso a paso)",
            "El error que arruina tu {problem_short} (y fix)",
            "{problem_short} en {duration} (sin complicarse)",
            "El truco para {problem_short} (repo gratis)",
        ]

    lines = [title_block(ctx)]
    lines.append("## 5 opciones de título (≤60 caracteres)\n\n")
    lines.append("| # | Título | Caracteres |\n|---|---|---|\n")
    for i, t in enumerate(titles, 1):
        title = t.format(repo=ctx["repo"], stack=ctx["stack"],
                         problem_short=problem_short, duration=ctx["duration"])
        title = title[:60]
        lines.append("| {} | {} | {} |\n".format(i, title, len(title)))
    lines.append("\n## 3 conceptos de miniatura (texto 2-4 palabras + elemento visual)\n\n")
    lines.append("1. **\"[2-4 PALABRAS]\"** — [Describe el elemento visual principal]. Alto contraste.\n")
    lines.append("2. **\"[2-4 PALABRAS]\"** — [Describe el elemento visual principal]. Fondo degradado.\n")
    lines.append("3. **\"[2-4 PALABRAS]\"** — [Describe el elemento visual principal]. Logo GitHub + play.\n")
    lines.append("\n> Recuerda: texto de miniatura de 2-4 palabras, alto contraste, legible en móvil.\n")
    return "".join(lines)


def gen_seo(ctx):
    short = is_short(ctx["duration"])
    chapters = (
        "0:00 Gancho\n0:03 Problema\n0:20 Demo\n0:40 Paso clave\n0:55 CTA"
        if short else
        "0:00 Gancho en 15 segundos\n0:15 Problema + promesa\n0:45 Demo 1\n1:15 Demo 2\n1:45 Demo 3\n2:15 Resultado + truco\n2:40 Error común\n2:55 CTA y repo"
    )
    lines = [title_block(ctx)]
    lines.append("## Descripción SEO (lista para copiar/pegar)\n\n")
    lines.append("```\n")
    lines.append("[Emoji] [Frase de valor en una línea].\n\n")
    lines.append("🔗 Repositorio:\n{}\n\n".format(ctx["repo"]))
    lines.append("📦 Stack: {}\n\n".format(ctx["stack"]))
    lines.append("⏱️ Capítulos:\n{}\n\n".format(chapters))
    lines.append("🎯 ¿Para quién? {}\n\n".format(ctx["audience"]))
    lines.append("💬 Cuéntame en los comentarios: [pregunta para engagement].\n\n")
    lines.append("👍 Suscríbete: cada semana un recurso nuevo.\n")
    lines.append("🔔 Activa la campanita.\n\n")
    lines.append("#hashtag1 #hashtag2 #hashtag3\n")
    lines.append("```\n\n")
    lines.append("## Palabras clave objetivo\n\n")
    lines.append("[lista de 10-15 keywords separadas por coma]\n")
    return "".join(lines)


def confirm_overwrite(existing_files, force):
    if not existing_files:
        return True
    print("Aviso: los siguientes archivos ya existen y serán sobrescritos:")
    for f in existing_files:
        print("  - {}".format(f))
    if force:
        print("(--force activo: sobrescribiendo sin confirmación)")
        return True
    try:
        ans = input("¿Sobrescribir? (s/N): ").strip().lower()
    except EOFError:
        ans = ""
    return ans in ("s", "si", "y", "yes")


def main():
    parser = argparse.ArgumentParser(description="Genera estrategia YouTube desde datos de proyecto.")
    parser.add_argument("--repo", help="Nombre o URL del repo")
    parser.add_argument("--problem", help="Problema que resuelve")
    parser.add_argument("--stack", help="Stack tecnológico / lenguaje")
    parser.add_argument("--audience", help="Público objetivo")
    parser.add_argument("--duration", help="Duración del video", default=None)
    parser.add_argument("--out", help="Directorio de salida", default=None)
    parser.add_argument("--force", action="store_true", help="Sobrescribir archivos existentes sin confirmar")
    args = parser.parse_args()

    args = build_context(args)

    if not args.duration:
        args.duration = "2-3 min"
    if not args.out:
        args.out = "./output"

    ctx = {
        "repo": args.repo,
        "problem": args.problem,
        "stack": args.stack,
        "audience": args.audience,
        "duration": args.duration,
    }

    slug = slugify(args.repo.split("/")[-1] if "/" in args.repo else args.repo)
    out_dir = args.out
    subdirs = {
        "ideas": os.path.join(out_dir, "ideas"),
        "guiones": os.path.join(out_dir, "guiones"),
        "titulos": os.path.join(out_dir, "titulos"),
        "seo": os.path.join(out_dir, "seo"),
    }
    for d in subdirs.values():
        os.makedirs(d, exist_ok=True)

    planned = [
        (os.path.join(subdirs["ideas"], "{}.md".format(slug)), gen_ideas(ctx)),
        (os.path.join(subdirs["guiones"], "{}.md".format(slug)), gen_guion(ctx)),
        (os.path.join(subdirs["titulos"], "{}.md".format(slug)), gen_titulos(ctx)),
        (os.path.join(subdirs["seo"], "{}.md".format(slug)), gen_seo(ctx)),
    ]

    existing = [p for p, _ in planned if os.path.exists(p)]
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
