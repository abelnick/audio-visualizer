<div align="center">

# 🎵 Audio Visualizer CLI

**Быстрая генерация стильных видео-визуализаций из ваших аудиофайлов с помощью Python и FFmpeg.**

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![FFmpeg](https://img.shields.io/badge/dependency-FFmpeg-red.svg)

[Демонстрация](#-демонстрация) • [Возможности](#-возможности) • [Быстрый старт](#%EF%B8%8F-быстрый-старт) • [Использование](#-использование)

</div>

---

## 📸 Демонстрация

| Режим `waves` (Волна) | Режим `spectrum` (Спектр) | Режим `bars` (Эквалайзер) |
| :---: | :---: | :---: |
| ![Waves Demo](assets/demo-waves.gif) | ![Spectrum Demo](assets/demo-spectrum.gif) | ![Bars Demo](assets/demo-bars.gif) |

---

## ✨ Возможности

- 🎨 **3 режима визуализации:**
  - `waves` — классическая осциллограмма / аудиоволна.
  - `spectrum` — радужная спектрограмма частот.
  - `bars` — динамические столбцы эквалайзера.
- 🌈 **Кастомизация фона:** Поддержка Hex-цветов (`0x111111`, `0x0f0c1b` и др.).
- ⚡ **Без тяжелых зависимостей:** Исполняется на чистом Python и системном FFmpeg.
- 📂 **Удобный вывод:** Автоматическое создание папки `output/` для готовых `.mp4`.

---

## ⚙️ Быстрый старт

### 1. Установите FFmpeg

Для работы скрипта требуется **FFmpeg**, добавленный в переменные окружения (`PATH`).

* **Windows:**
  ```bash
  winget install FFmpeg
  ```

* **macOS:**
  ```bash
  brew install ffmpeg
  ```

* **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install ffmpeg
  ```

### 2. Клонируйте репозиторий
```bash
git clone https://github.com/abelnick/audio-visualizer.git
cd audio-visualizer
```

---

## 🚀 Использование

Базовый запуск (создаст видео с визуализацией `waves`):
```bash
python main.py -i track.mp3
```

### Примеры с флагами

* **Волна на темном фоне:**
  ```bash
  python main.py -i track.mp3 -m waves -c "0x0a0a1a"
  ```

* **Радужная спектрограмма:**
  ```bash
  python main.py -i track.mp3 -m spectrum
  ```

* **Эквалайзер в формате .wav:**
  ```bash
  python main.py -i track.wav -m bars
  ```

---

## 📋 Аргументы командной строки

| Аргумент | Короткий | Описание | По умолчанию |
| :--- | :--- | :--- | :--- |
| `--input` | `-i` | **[Обязательный]** Путь к аудиофайлу (`.mp3`, `.wav`) | — |
| `--output` | `-o` | Путь для сохранения `.mp4` файла | `output/<name>_<mode>.mp4` |
| `--mode` | `-m` | Режим визуализатора (`waves`, `spectrum`, `bars`) | `waves` |
| `--color` | `-c` | Цвет фона в HEX формате (`0xRRGGBB`) | `0x111111` |

---

<p align="center">
  <small>Разработано в учебных целях. Лицензия <a href="LICENSE">MIT</a>.</small>
</p>
