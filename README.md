<div align="center">



Audio Visualizer CLI



Быстрая генерация стильных видео-визуализаций из ваших аудиофайлов с помощью Python и FFmpeg.













Возможности • Быстрый старт • Использование



</div>



✨ Возможности

🎨 3 режима визуализации:

waves — классическая осциллограмма / аудиоволна.

spectrum — радужная спектрограмма частот.

bars — динамические столбцы эквалайзера.

🌈 Кастомизация фона: Поддержка Hex-цветов (0x111111, 0x0f0c1b и др.).

⚡ Без тяжелых зависимостей: Исполняется на чистом Python и системном FFmpeg.

📂 Удобный вывод: Автоматическое создание папки output/ для готовых .mp4.

⚙️ Быстрый старт

1\. Установите FFmpeg



Для работы скрипта требуется FFmpeg, добавленный в переменные окружения (PATH).



Windows:



winget install FFmpeg



macOS:



brew install ffmpeg



Linux (Ubuntu/Debian):



sudo apt update \&\& sudo apt install ffmpeg

2\. Клонируйте репозиторий

git clone https://github.com/abelnick/audio-visualizer.git

cd audio-visualizer

🚀 Использование



Базовый запуск (создаст видео с визуализацией waves):



python main.py -i track.mp3

Примеры с флагами



Волна на темном фоне:



python main.py -i track.mp3 -m waves -c "0x0a0a1a"



Радужная спектрограмма:



python main.py -i track.mp3 -m spectrum



Эквалайзер в формате .wav:



python main.py -i track.wav -m bars

📋 Аргументы командной строки

Аргумент	Короткий	Описание	По умолчанию

\--input	-i	\[Обязательный] Путь к аудиофайлу (.mp3, .wav)	—

\--output	-o	Путь для сохранения .mp4 файла	output/<name>\_<mode>.mp4

\--mode	-m	Режим визуализатора (waves, spectrum, bars)	waves

\--color	-c	Цвет фона в HEX формате (0xRRGGBB)	0x111111



<p align="center"> <small>Разработано в учебных целях. Лицензия <a href="LICENSE">MIT</a>.</small> </p>

