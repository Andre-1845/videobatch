from pathlib import Path
import subprocess
import time

# ==========================================
# CONFIGURAÇÃO
# ==========================================

FFMPEG = Path("bin/ffmpeg")
ENTRADA = Path("testes")
SAIDA = Path("saida")

SAIDA.mkdir(exist_ok=True)

# ==========================================
# INÍCIO
# ==========================================

print("=" * 50)
print("VideoBatch v0.1")
print("=" * 50)

arquivos = list(ENTRADA.glob("*.mov"))

print(f"\nArquivos encontrados: {len(arquivos)}\n")

inicio = time.time()

for i, arquivo in enumerate(arquivos, start=1):

    destino = SAIDA / f"{arquivo.stem}.mp4"

    print(f"[{i}/{len(arquivos)}] {arquivo.name}")

    comando = [
        str(FFMPEG),
        "-i",
        str(arquivo),
        str(destino)
    ]

    resultado = subprocess.run(
        comando,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if resultado.returncode == 0:
        print("   ✅ Convertido\n")
    else:
        print("   ❌ Erro\n")

fim = time.time()

print("=" * 50)
print("Conversão finalizada.")
print(f"Tempo: {fim - inicio:.2f} segundos")
print("=" * 50)