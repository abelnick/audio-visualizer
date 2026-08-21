import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
from main import generate_video

# Настройка стиля CustomTkinter
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class VisualizerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Audio Visualizer CLI / GUI")
        self.geometry("520x520")
        self.resizable(False, False)

        # Переменные
        self.audio_path = ""
        self.image_path = ""

        self._build_ui()

    def _build_ui(self):
        # Заголовок
        lbl_title = ctk.CTkLabel(
            self,
            text="🎵 Audio Visualizer",
            font=ctk.CTkFont(size=22, weight="bold"),
        )
        lbl_title.pack(pady=(15, 10))

        # --- СЕКЦИЯ 1: АУДИО ---
        frame_audio = ctk.CTkFrame(self)
        frame_audio.pack(fill="x", padx=20, pady=8)

        self.lbl_audio = ctk.CTkLabel(
            frame_audio,
            text="Аудиофайл не выбран",
            anchor="w",
            text_color="gray",
        )
        self.lbl_audio.pack(side="left", padx=10, expand=True, fill="x")

        btn_audio = ctk.CTkButton(
            frame_audio, text="Обзор...", width=90, command=self._browse_audio
        )
        btn_audio.pack(side="right", padx=10, pady=8)

        # --- СЕКЦИЯ 2: ОБЛОЖКА ---
        frame_image = ctk.CTkFrame(self)
        frame_image.pack(fill="x", padx=20, pady=8)

        self.lbl_image = ctk.CTkLabel(
            frame_image,
            text="Обложка не выбрана (опционально)",
            anchor="w",
            text_color="gray",
        )
        self.lbl_image.pack(side="left", padx=10, expand=True, fill="x")

        btn_image = ctk.CTkButton(
            frame_image, text="Обзор...", width=90, command=self._browse_image
        )
        btn_image.pack(side="right", padx=10, pady=8)

        # ПРЕВЬЮ ОБЛОЖКИ (Pillow)
        self.lbl_preview = ctk.CTkLabel(self, text="", height=100)
        self.lbl_preview.pack(pady=5)

        # --- СЕКЦИЯ 3: РЕЖИМ ---
        frame_mode = ctk.CTkFrame(self)
        frame_mode.pack(fill="x", padx=20, pady=8)

        ctk.CTkLabel(
            frame_mode,
            text="Режим визуализации:",
            font=ctk.CTkFont(weight="bold"),
        ).pack(anchor="w", padx=10, pady=(8, 2))

        self.mode_var = ctk.StringVar(value="waves")
        modes = [
            ("Волна (waves)", "waves"),
            ("Спектр (spectrum)", "spectrum"),
            ("Эквалайзер (bars)", "bars"),
        ]
        for text, val in modes:
            rb = ctk.CTkRadioButton(
                frame_mode, text=text, value=val, variable=self.mode_var
            )
            rb.pack(anchor="w", padx=20, pady=4)

        # --- КНОПКА ЗАПУСКА И СТАТУС ---
        self.btn_run = ctk.CTkButton(
            self,
            text="🚀 Сгенерировать видео",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            command=self._start_generation,
        )
        self.btn_run.pack(pady=(15, 5))

        self.lbl_status = ctk.CTkLabel(
            self,
            text="Готов к работе",
            font=ctk.CTkFont(size=12, slant="italic"),
            text_color="gray",
        )
        self.lbl_status.pack()

    def _browse_audio(self):
        file = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav")]
        )
        if file:
            self.audio_path = file
            filename = file.split("/")[-1]
            self.lbl_audio.configure(text=filename, text_color="white")

    def _browse_image(self):
        file = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
        )
        if file:
            self.image_path = file
            filename = file.split("/")[-1]
            self.lbl_image.configure(text=filename, text_color="white")

            # Генерация миниатюры с помощью Pillow
            try:
                img = Image.open(file)
                ctk_img = ctk.CTkImage(
                    light_image=img, dark_image=img, size=(120, 70)
                )
                self.lbl_preview.configure(image=ctk_img)
            except Exception:
                pass

    def _start_generation(self):
        if not self.audio_path:
            messagebox.showwarning("Ошибка", "Пожалуйста, выберите аудиофайл!")
            return

        self.btn_run.configure(state="disabled")
        self.lbl_status.configure(
            text="⏳ Генерация видео... Пожалуйста, подождите...",
            text_color="yellow",
        )

        threading.Thread(target=self._run_process, daemon=True).start()

    def _run_process(self):
        try:
            out_file = generate_video(
                audio_path=self.audio_path,
                image_path=self.image_path if self.image_path else None,
                mode=self.mode_var.get(),
            )
            self.after(0, lambda: self._on_success(out_file))
        except Exception as e:
            self.after(0, lambda: self._on_error(str(e)))

    def _on_success(self, out_file):
        self.btn_run.configure(state="normal")
        self.lbl_status.configure(
            text="✅ Успешно завершено!", text_color="#00FFCC"
        )
        messagebox.showinfo(
            "Успех", f"Видео сгенерировано и сохранено:\n{out_file}"
        )

    def _on_error(self, err_msg):
        self.btn_run.configure(state="normal")
        self.lbl_status.configure(
            text="❌ Ошибка при генерации", text_color="red"
        )
        messagebox.showerror("Ошибка", f"Произошла ошибка:\n{err_msg}")


if __name__ == "__main__":
    app = VisualizerApp()
    app.mainloop()