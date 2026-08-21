import argparse
import os
import subprocess
import sys
from pathlib import Path


def get_ffmpeg_path() -> str:
    """Возвращает путь к FFmpeg: использует вшитый файл при запуске .exe

    или системную команду при обычном запуске через Python.
    """
    if getattr(sys, "frozen", False):
        # Если программа запущена из скомпилированного .exe
        bundle_dir = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
        embedded_ffmpeg = os.path.join(bundle_dir, "ffmpeg.exe")
        if os.path.exists(embedded_ffmpeg):
            return embedded_ffmpeg

    # При обычном запуске через Python
    local_ffmpeg = Path(__file__).parent / "ffmpeg.exe"
    if local_ffmpeg.exists():
        return str(local_ffmpeg)

    # Фоллбэк на системный FFmpeg
    return "ffmpeg"


def get_filter_complex(mode: str, bg_color: str) -> str:
    """Формирует граф фильтров FFmpeg в зависимости от выбранного режима."""

    # 1. Классическая волна
    if mode == "waves":
        vis_filter = "[1:a]showwaves=s=1280x360:mode=line:colors=0x00FFCC[vis];"

    # 2. Цветная спектрограмма
    elif mode == "spectrum":
        vis_filter = (
            "[1:a]showspectrum=s=1280x360:mode=combined:color=rainbow:slide=scroll[vis];"
        )

    # 3. Столбцы гистограммы частот
    elif mode == "bars":
        vis_filter = (
            "[1:a]showfreqs=s=1280x360:mode=bar:ascale=log:fscale=log:colors=0xFF5500[vis];"
        )

    else:
        raise ValueError(f"Неизвестный режим: {mode}")

    # Центрируем визуализацию поверх фона
    overlay_filter = "[0:v][vis]overlay=(W-w)/2:(H-h)/2[v]"

    return vis_filter + overlay_filter


def generate_video(
    audio_path: str,
    output_path: str,
    bg_color: str = "0x111111",
    mode: str = "waves",
):
    audio = Path(audio_path)
    if not audio.exists():
        print(f"Ошибка: Файл {audio_path} не найден.")
        sys.exit(1)

    # Определяем путь к бинарнику FFmpeg (вшитому или системному)
    ffmpeg_bin = get_ffmpeg_path()

    if not output_path:
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)
        output_path = output_dir / f"{audio.stem}_{mode}.mp4"

    print(f"Обработка файла '{audio.name}' в режиме '{mode}'...")

    filter_complex = get_filter_complex(mode, bg_color)

    cmd = [
        ffmpeg_bin,
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"color=c={bg_color}:s=1280x720:r=30",
        "-i",
        str(audio),
        "-filter_complex",
        filter_complex,
        "-map",
        "[v]",
        "-map",
        "1:a",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(output_path),
    ]

    try:
        subprocess.run(cmd, check=True)
        print(f"\nГотово! Видео сохранено в: {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"\nОшибка при выполнении FFmpeg: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Генератор видео-визуализатора из аудиофайлов"
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Путь к аудиофайлу (.mp3, .wav)",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Путь для сохранения .mp4",
    )
    parser.add_argument(
        "-c",
        "--color",
        default="0x111111",
        help="Цвет фона в hex (например, 0x111111 или 0x000000)",
    )
    parser.add_argument(
        "-m",
        "--mode",
        choices=["waves", "spectrum", "bars"],
        default="waves",
        help="Тип визуализации: waves (волна), spectrum (спектр), bars (столбцы)",
    )

    args = parser.parse_args()
    generate_video(args.input, args.output, args.color, args.mode)


if __name__ == "__main__":
    main()