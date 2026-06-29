from pathlib import Path
from converter import converter_video
import tkinter as tk
from tkinter import filedialog
import subprocess
import time
from datetime import datetime

# ==========================================
# CONFIGURAÇÃO
# ==========================================

FFMPEG = Path("bin/ffmpeg")
root = tk.Tk()
root.withdraw()

entrada = filedialog.askdirectory(
    title="Selecione a pasta de origem"
)

if not entrada:
    print("Operação cancelada.")
    exit()

saida = filedialog.askdirectory(
    title="Selecione a pasta de destino"
)

if not saida:
    print("Operação cancelada.")
    exit()

ENTRADA = Path(entrada)
SAIDA = Path(saida)

SAIDA.mkdir(exist_ok=True)

# ==========================================
# PERFIS DE CONVERSÃO
# ==========================================

PERFIS = {

    "1": {
        "nome": "Muito rápido",
        "video_codec": "libx264",
        "audio_codec": "aac",
        "preset": "veryfast",
        "crf": "23"
    },

    "2": {
        "nome": "Balanceado",
        "video_codec": "libx264",
        "audio_codec": "aac",
        "preset": "fast",
        "crf": "22"
    },

    "3": {
        "nome": "Alta qualidade",
        "video_codec": "libx264",
        "audio_codec": "aac",
        "preset": "medium",
        "crf": "20"
    },

    "4": {
        "nome": "Compactação máxima",
        "video_codec": "libx264",
        "audio_codec": "aac",
        "preset": "slow",
        "crf": "28"
    }

}

print()
print("=" * 60)
print("PERFIL DE CONVERSÃO")
print("=" * 60)

for codigo, perfil in PERFIS.items():
    print(f"{codigo} - {perfil['nome']}")

print()

while True:

    opcao = input("Escolha o perfil: ")

    if opcao in PERFIS:
        break

    print("Opção inválida.\n")

PERFIL = PERFIS[opcao]
print()
print("=" * 60)
print()
print(f"Perfil selecionado: {PERFIL['nome']}")
print()

print(f"Codec de vídeo : {PERFIL['video_codec']}")
print(f"Codec de áudio : {PERFIL['audio_codec']}")
print(f"Preset         : {PERFIL['preset']}")
print(f"CRF            : {PERFIL['crf']}")
print("=" * 60)
print()

# ==========================================
# INÍCIO
# ==========================================

print("=" * 60)
print("VideoBatch v0.3")
print("=" * 60)

print(f"Início : {datetime.now():%d/%m/%Y %H:%M:%S}")
print(f"Origem : {ENTRADA.resolve()}")
print(f"Destino: {SAIDA.resolve()}")

# arquivos = list(ENTRADA.glob("*.mov"))
FORMATOS = [
    "*.mov",
    "*.MOV"
]

arquivos = []

for formato in FORMATOS:
    arquivos.extend(ENTRADA.rglob(formato))

print(f"\nArquivos encontrados: {len(arquivos)}\n")

print("=" * 60)

inicio = time.time()

for i, arquivo in enumerate(arquivos, start=1):

    if arquivo.name.startswith("._"):
        continue

    # destino = SAIDA / f"{arquivo.stem}.mp4"

    relativo = arquivo.relative_to(ENTRADA)

    destino = SAIDA / relativo.with_suffix(".mp4")

    destino.parent.mkdir(
    parents=True,
    exist_ok=True
)

    print(f"[{i}/{len(arquivos)}] {arquivo.name}")

    if destino.exists():
        print(f"⏭ Pulando: {arquivo.name}")
        continue

    ok = converter_video(
        arquivo,
        destino,
        PERFIL
    )

    if ok:
        print("   ✅ Convertido\n")
    else:
        print("   ❌ Erro\n")

fim = time.time()

print("=" * 50)
print("Conversão finalizada.")
print(f"Tempo: {fim - inicio:.2f} segundos")
print("=" * 50)