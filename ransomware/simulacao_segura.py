"""Ransomware demonstrativo seguro: criptografa somente cópias de arquivos de teste.

O script nunca procura arquivos fora da pasta de laboratório e não altera os
arquivos originais. A chave é gerada localmente para permitir a recuperação.
"""
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

LAB = Path.cwd() / "laboratorio_ransomware"
ORIGINAL = LAB / "originais_de_teste"
ENCRYPTED = LAB / "copias_criptografadas"
RECOVERED = LAB / "arquivos_recuperados"
KEY_FILE = LAB / "chave_teste.key"
NOTE = ENCRYPTED / "AVISO_SIMULACAO.txt"

SAMPLES = {
    "anotacoes.txt": "Arquivo fictício de laboratório: nenhuma informação pessoal.\n",
    "relatorio.txt": "Relatório de teste para demonstrar recuperação de dados.\n",
    "leia-me.txt": "Este conteúdo foi criado automaticamente pelo projeto educacional.\n",
}


def preparar_laboratorio():
    ORIGINAL.mkdir(parents=True, exist_ok=True)
    for name, text in SAMPLES.items():
        path = ORIGINAL / name
        if not path.exists():
            path.write_text(text, encoding="utf-8")
    LAB.mkdir(parents=True, exist_ok=True)
    if not KEY_FILE.exists():
        KEY_FILE.write_bytes(Fernet.generate_key())
    print(f"Originais de teste: {ORIGINAL}")
    print(f"Chave local de teste: {KEY_FILE}")


def carregar_fernet():
    if not KEY_FILE.exists():
        raise FileNotFoundError("Chave não encontrada. Execute primeiro a opção 1.")
    return Fernet(KEY_FILE.read_bytes())


def criptografar_copias():
    preparar_laboratorio()
    fernet = carregar_fernet()
    ENCRYPTED.mkdir(parents=True, exist_ok=True)
    total = 0
    for source in ORIGINAL.iterdir():
        if source.is_file() and source.suffix == ".txt":
            target = ENCRYPTED / f"{source.name}.simulado"
            target.write_bytes(fernet.encrypt(source.read_bytes()))
            total += 1
    NOTE.write_text(
        "NOTA DE RESGATE — SIMULAÇÃO EDUCACIONAL\n\n"
        "Isto é apenas uma demonstração. Nenhum resgate é solicitado. "
        "Foram criptografadas somente cópias de arquivos fictícios do laboratório. "
        "Os originais continuam intactos.\n",
        encoding="utf-8",
    )
    print(f"Concluído: {total} cópias de teste criptografadas.")
    print(f"Originais intactos: {ORIGINAL}")
    print(f"Cópias de demonstração: {ENCRYPTED}")


def descriptografar_copias():
    if not ENCRYPTED.exists():
        print("Nenhuma cópia encontrada. Execute primeiro a opção 1.")
        return
    try:
        fernet = carregar_fernet()
    except FileNotFoundError as exc:
        print(exc)
        return
    RECOVERED.mkdir(parents=True, exist_ok=True)
    total = 0
    for source in ENCRYPTED.glob("*.txt.simulado"):
        try:
            clear = fernet.decrypt(source.read_bytes())
        except InvalidToken:
            print(f"Não foi possível descriptografar: {source.name}")
            continue
        target = RECOVERED / source.name.removesuffix(".simulado")
        target.write_bytes(clear)
        total += 1
    print(f"Recuperação concluída: {total} arquivo(s) restaurado(s) em {RECOVERED}")
    print("Compare os arquivos recuperados com os originais de teste.")


def limpar_copias():
    # Remove apenas os artefatos gerados de demonstração, nunca os originais ou a chave.
    if ENCRYPTED.exists():
        for item in ENCRYPTED.iterdir():
            if item.is_file():
                item.unlink()
        ENCRYPTED.rmdir()
        print("Cópias criptografadas e nota demonstrativa removidas.")
    else:
        print("Não há cópias de demonstração para limpar.")


def main():
    print("=== Laboratório seguro: ransomware ===")
    print("1. Criar arquivos de teste e criptografar cópias")
    print("2. Descriptografar cópias para a pasta de recuperação")
    print("3. Limpar somente as cópias criptografadas")
    choice = input("Escolha 1, 2 ou 3: ").strip()
    if choice == "1":
        criptografar_copias()
    elif choice == "2":
        descriptografar_copias()
    elif choice == "3":
        limpar_copias()
    else:
        print("Opção inválida. Nenhuma ação realizada.")


if __name__ == "__main__":
    main()
