import argparse
import os
import subprocess
import sys
from pathlib import Path


def get_ffmpeg_path() -> str:
    """Возвращает путь к FFmpeg (вшитому в .exe или системному)."""
    if getattr(sys, "frozen", False):
        bundle_dir = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
        embedded_ffmpeg = os.path.join(bundle_dir, "ffmpeg.exe")
        if os.path.exists(embedded_ffmpeg):
            return embedded_ffmpeg

    local_ffmpeg = Path(__file__).parent / "ffmpeg.exe"
    if local_ffmpeg.exists():
        return str(local_ffmpeg)

    return "ffmpeg"


def get_filter_complex(mode: str, has_image: bool, bg_color: str) -> str:
    """Формирует граф фильтров FFmpeg."""
    
    # Подготовка фонового слоя [bg]
    if has_image:
        # Масштабируем обложку под 1280x720 с обрезкой лишнего без искажения пропорций
        bg_prep = "[0:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720[bg];"
        audio_idx = "1"
    else:
        bg_prep = ""
        audio_idx = "1"

    # Создание слоя визуализатора [vis]
    if mode == "waves":
        vis_filter = f"[{audio_idx}:a]showwaves=s=1280x360:mode=line:colors=0x00FFCC[vis];"
    elif mode == "spectrum":
        vis_filter = f"[{audio_idx}:a]showspectrum=s=1280x360:mode=combined:color=rainbow:slide=scroll[vis];"
    elif mode == "bars":
        vis_filter = f"[{audio_idx}:a]showfreqs=s=1280x360:mode=bar:ascale=log:fscale=log:colors=0xFF5500[vis];"
    else:
        raise ValueError(f"Неизвестный режим: {mode}")

    # Наложение визуализатора поверх фона [bg] или [0:v]
    bg_stream = "[bg]" if has_image else "[0:v]"
    overlay_filter = f"{bg_stream}[vis]overlay=(W-w)/2:(H-h)/2[v]"

    return bg_prep + vis_filter + overlay_filter


def generate_video(
    audio_path: str,
    output_path: str = None,
    image_path: str = None,
    bg_color: str = "0x111111",
    mode: str = "waves",
):
    audio = Path(audio_path)
    if not audio.exists():
        raise FileNotFoundError(f"Аудиофайл не найден: {audio_path}")

    has_image = False
    if image_path:
        img = Path(image_path)
        if img.exists():
            has_image = True
        else:
            print(f"Предупреждение: Обложка {image_path} не найдена. Используем однотонный фон.")

    ffmpeg_bin = get_ffmpeg_path()

    if not output_path:
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)
        output_path = output_dir / f"{audio.stem}_{mode}.mp4"

    cmd = [ffmpeg_bin, "-y"]

    # Входные файлы
    if has_image:
        cmd.extend(["-loop", "1", "-i", str(image_path)])
    else:
        cmd.extend(["-f", "lavfi", "-i", f"color=c={bg_color}:s=1280x720:r=30"])

    cmd.extend(["-i", str(audio)])

    # Фильтры
    filter_complex = get_filter_complex(mode, has_image, bg_color)
    audio_map_idx = "1:a"

    cmd.extend([
        "-filter_complex", filter_complex,
        "-map", "[v]",
        "-map", audio_map_idx,
        "-c:v", "libx264",
        "-preset", "fast",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(output_path),
    ])

    subprocess.run(cmd, check=True)
    return str(output_path)


def main():
    parser = argparse.ArgumentParser(description="Генератор видео-визуализатора из аудиофайлов")
    parser.add_argument("-i", "--input", required=True, help="Путь к аудиофайлу (.mp3, .wav)")
    parser.add_argument("-img", "--image", default=None, help="Путь к фоновому изображению (.jpg, .png)")
    parser.add_argument("-o", "--output", default=None, help="Путь для сохранения .mp4")
    parser.add_argument("-c", "--color", default="0x111111", help="Цвет фона в hex (если нет обложки)")
    parser.add_argument("-m", "--mode", choices=["waves", "spectrum", "bars"], default="waves", help="Режим визуализатора")

    args = parser.parse_args()
    generate_video(args.input, args.output, args.image, args.color, args.mode)


if __name__ == "__main__":
    main()