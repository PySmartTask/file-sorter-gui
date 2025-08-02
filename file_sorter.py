import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# --- Правила сортировки ---
file_categories = {
    "Фото": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"],
    "Документы": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".xls", ".ppt", ".pptx", ".odt"],
    "Архивы": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Видео": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
    "Музыка": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Программы": [".exe", ".msi", ".bat", ".sh"],
    "Код": [".py", ".js", ".html", ".css", ".json", ".xml"]
}

# Папка для файлов, которые не попали ни в одну категорию
other_folder_name = "Остальное"


# --- Функция сортировки ---
def sort_files(folder_path):
    if not os.path.exists(folder_path):
        return {"error": "Папка не найдена"}

    # Создаём папки
    for category in file_categories:
        os.makedirs(os.path.join(folder_path, category), exist_ok=True)
    os.makedirs(os.path.join(folder_path, other_folder_name), exist_ok=True)

    moved = 0
    skipped = 0

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isdir(file_path):
            continue  # Пропускаем папки

        _, ext = os.path.splitext(filename.lower())
        target_folder = None

        for category, extensions in file_categories.items():
            if ext in extensions:
                target_folder = os.path.join(folder_path, category)
                break

        if not target_folder:
            target_folder = os.path.join(folder_path, other_folder_name)

        try:
            shutil.move(file_path, target_folder)
            moved += 1
        except Exception as e:
            print(f"Ошибка при перемещении {filename}: {e}")
            skipped += 1

    return {"moved": moved, "skipped": skipped}


# --- GUI ---
def run_gui():
    # Создаём окно
    root = tk.Tk()
    root.title("Сортировщик файлов")
    root.geometry("600x400")
    root.resizable(False, False)

    folder_path = tk.StringVar()

    # --- Функции для кнопок ---
    def choose_folder():
        path = filedialog.askdirectory()
        if path:
            folder_path.set(path)

    def start_sorting():
        path = folder_path.get()
        if not path:
            messagebox.showwarning("Предупреждение", "Выберите папку!")
            return

        result = sort_files(path)

        if "error" in result:
            messagebox.showerror("Ошибка", result["error"])
        else:
            message = f"✅ Готово!\n\nПеремещено: {result['moved']}\nПропущено: {result['skipped']}\n\nПроверьте папку:\n{path}"
            messagebox.showinfo("Результат", message)

    # --- Интерфейс ---
    tk.Label(root, text="Сортировщик файлов по типам", font=("Arial", 16, "bold")).pack(pady=20)

    tk.Label(root, text="Папка для сортировки:", font=("Arial", 12)).pack(pady=5)

    frame = tk.Frame(root)
    frame.pack(pady=5, fill="x", padx=50)

    tk.Entry(frame, textvariable=folder_path, width=50, font=("Arial", 10)).pack(side="left", fill="x", expand=True)
    tk.Button(frame, text="Выбрать", command=choose_folder, font=("Arial", 10)).pack(side="left", padx=5)

    tk.Button(
        root,
        text="Сортировать файлы",
        command=start_sorting,
        bg="#4CAF50",
        fg="white",
        font=("Arial", 12),
        width=20,
        height=2
    ).pack(pady=30)

    # Подсказка
    tk.Label(
        root,
        text="Файлы будут сортироваться по:\nФото, Документы, Архивы, Видео, Музыка и др.",
        font=("Arial", 10),
        fg="gray"
    ).pack(pady=10)

    # Запуск
    root.mainloop()


# --- Запуск ---
if __name__ == "__main__":
    run_gui()