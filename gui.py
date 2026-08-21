import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from main import generate_video


class VisualizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Visualizer CLI / GUI")
        self.root.geometry("520x400")
        self.root.resizable(False, False)

        # Переменные формы
        self.audio_path = tk.StringVar()
        self.image_path = tk.StringVar()
        self.mode_var = tk.StringVar(value="waves")

        self._build_ui()

    def _build_ui(self):
        padding = {'px': 15, 'py': 8}

        # Выбор Аудио
        frame_audio = ttk.LabelFrame(self.root, text=" 🎵 Аудиофайл (MP3 / WAV) ")
        frame_audio.pack(fill="x", padx=padding['px'], pady=padding['py'])

        ttk.Entry(frame_audio, textvariable=self.audio_path, width=45).pack(side="left", padx=5, pady=5)
        ttk.Button(frame_audio, text="Обзор...", command=self._browse_audio).pack(side="right", padx=5, pady=5)

        # Выбор Обложки
        frame_image = ttk.LabelFrame(self.root, text=" 🖼 Обложка / Фон (Опционально) ")
        frame_image.pack(fill="x", padx=padding['px'], pady=padding['py'])

        ttk.Entry(frame_image, textvariable=self.image_path, width=45).pack(side="left", padx=5, pady=5)
        ttk.Button(frame_image, text="Обзор...", command=self._browse_image).pack(side="right", padx=5, pady=5)

        # Настройки режима
        frame_mode = ttk.LabelFrame(self.root, text=" 🎨 Режим визуализации ")
        frame_mode.pack(fill="x", padx=padding['px'], pady=padding['py'])

        modes = [("Волна (waves)", "waves"), ("Спектр (spectrum)", "spectrum"), ("Эквалайзер (bars)", "bars")]
        for text, val in modes:
            ttk.Radiobutton(frame_mode, text=text, value=val, variable=self.mode_var).pack(anchor="w", padx=10, pady=2)

        # Кнопка генерации и Статус
        self.btn_run = ttk.Button(self.root, text="🚀 Сгенерировать видео", command=self._start_generation)
        self.btn_run.pack(pady=15)

        self.lbl_status = ttk.Label(self.root, text="Готов к работе", font=("Arial", 9, "italic"))
        self.lbl_status.pack()

    def _browse_audio(self):
        file = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
        if file:
            self.audio_path.set(file)

    def _browse_image(self):
        file = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png")])
        if file:
            self.image_path.set(file)

    def _start_generation(self):
        if not self.audio_path.get():
            messagebox.showwarning("Ошибка", "Пожалуйста, выберите аудиофайл!")
            return

        self.btn_run.config(state="disabled")
        self.lbl_status.config(text="⏳ Генерация видео... Пожалуйста, подождите...")

        # Запуск обработки в отдельном потоке, чтобы GUI не зависал
        threading.Thread(target=self._run_process, daemon=True).start()

    def _run_process(self):
        try:
            out_file = generate_video(
                audio_path=self.audio_path.get(),
                image_path=self.image_path.get() if self.image_path.get() else None,
                mode=self.mode_var.get(),
            )
            self.root.after(0, lambda: self._on_success(out_file))
        except Exception as e:
            self.root.after(0, lambda: self._on_error(str(e)))

    def _on_success(self, out_file):
        self.btn_run.config(state="normal")
        self.lbl_status.config(text="✅ Успешно завершено!")
        messagebox.showinfo("Успех", f"Видео сгенерировано и сохранено:\n{out_file}")

    def _on_error(self, err_msg):
        self.btn_run.config(state="normal")
        self.lbl_status.config(text="❌ Ошибка при генерации")
        messagebox.showerror("Ошибка", f"Произошла ошибка:\n{err_msg}")


if __name__ == "__main__":
    root = tk.Tk()
    app = VisualizerApp(root)
    root.mainloop()