"""Registro de eventos fictícios — não captura teclado real."""
from pathlib import Path
from datetime import datetime

OUTPUT_DIR = Path.cwd() / "laboratorio_keylogger"
OUTPUT_FILE = OUTPUT_DIR / "eventos_ficticios.txt"

EVENTOS_DEMO = [
    ("H", "tecla fictícia"),
    ("o", "tecla fictícia"),
    ("l", "tecla fictícia"),
    ("a", "tecla fictícia"),
    ("ENTER", "tecla fictícia"),
    ("[marcador_de_senha_ficticia]", "marcador didático; não é uma senha real"),
]


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    lines = [
        "DEMONSTRAÇÃO EDUCACIONAL — EVENTOS FICTÍCIOS",
        f"Gerado em: {datetime.now().isoformat(timespec='seconds')}",
        "Aviso: nenhum evento foi capturado do teclado real.",
        "",
    ]
    lines.extend(f"Evento: {key!r} | Tipo: {kind}" for key, kind in EVENTOS_DEMO)
    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Registro demonstrativo criado em: {OUTPUT_FILE}")
    print("Somente eventos fictícios foram gravados; nenhum dado foi enviado.")


if __name__ == "__main__":
    main()
