from pathlib import Path
import subprocess

FFMPEG = Path("bin/ffmpeg")


def converter_video(origem, destino, perfil):

    comando = [

    str(FFMPEG),

    "-i",
    str(origem),

    "-c:v",
    perfil["video_codec"],

    "-preset",
    perfil["preset"],

    "-crf",
    perfil["crf"],

    "-c:a",
    perfil["audio_codec"],

    str(destino)

]

    processo = subprocess.Popen(
        comando,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    stdout, stderr = processo.communicate()

    return processo.returncode == 0