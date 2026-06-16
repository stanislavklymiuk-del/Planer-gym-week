import json
import os
import tkinter as tk
from tkinter import messagebox, ttk

# Файл для збереження даних
FAJL_DANHYH = "workout_calendar.json"

# Шаблон календаря
POCHATKOVYJ_KALENDAR = {
    "Понеділок": [],
    "Вівторок": [],
    "Середа": [],
    "Четвер": [],
    "П'ятниця": [],
    "Субота": [],
    "Неділя": []
}

def zavantazhyty_danis():
    if not os.path.exists(FAJL_DANHYH) or os.stat(FAJL_DANHYH).st_size == 0:
        with open(FAJL_DANHYH, "w", encoding="utf-8") as f:
            json.dump(POCHATKOVYJ_KALENDAR, f, indent=4, ensure_ascii=False)
            return POCHATKOVYJ_KALENDAR
    with open(FAJL_DANHYH, "r", encoding="utf-8") as f:
        return json.load(f)

def zberegty_danis(danis):
    with open(FAJL_DANHYH, "w", encoding="utf-8") as f:
        json.dump(danis, f, indent=4, ensure_ascii=False)

class WorkoutApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Календар Тренувань")
        self.root.geometry("780x570")
        self.root.configure(bg="#f0f4f8")
        
        self.kalendar = zavantazhyty_danis()
        
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TLabel", font=("Helvetica", 11), bg="#f0f4f8")
        self.style.configure("TButton", font=("Helvetica", 10, "bold"), padding=6)
        
        title_label = tk.Label(
            root, text="💪 МІЙ ПЛАНЕР ТРЕНУВАНЬ", 
            font=("Helvetica", 18, "bold"), fg="#1a365d", bg="#f0f4f8"
        )
        title_label.pack(pady=15)
        
        # ---- ВЕРХНЯ ПАНЕЛЬ (Введення даних) ----
        input_frame = tk.LabelFrame(
            root, text=" Керування вправами (Додавання / Редагування) ", 
            font=("Helvetica", 11, "bold"), fg="#2b6cb0", bg="#ffffff", bd=2, relief="groove"
        )
        input_frame.pack(padx=20, fill="x", pady=10)
        
        # Вибір дня тижня
        tk.Label(input_frame, text="День:", bg="#ffffff", font=("Helvetica", 10)).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.day_combobox = ttk.Combobox(input_frame, values=list(self.kalendar.keys()), state="readonly", width=12)
        self.day_combobox.current(0)
        self.day_combobox.grid(row=0, column=1, padx=5, pady=10)
        self.day_combobox.bind("<<ComboboxSelected>>", self.on_day_change)
        
        # Назва вправи
        tk.Label(input_frame, text="Вправа:", bg="#ffffff", font=("Helvetica", 10)).grid(row=0, column=2, padx=10, pady=10, sticky="e")
        self.entry_nazva = ttk.Entry(input_frame, width=18)
        self.entry_nazva.grid(row=0, column=3, padx=5, pady=10)
        
        # Підходи
        tk.Label(input_frame, text="Підходи:", bg="#ffffff", font=("Helvetica", 10)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.entry_pidhody = ttk.Entry(input_frame, width=8)
        self.entry_pidhody.grid(row=1, column=1, padx=5, pady=10, sticky="w")
        
        # Повторення
        tk.Label(input_frame, text="Повторення:", bg="#ffffff", font=("Helvetica", 10)).grid(row=1, column=2, padx=10, pady=10, sticky="e")
        self.entry_povtorenya = ttk.Entry(input_frame, width=8)
        self.entry_povtorenya.grid(row=1, column=3, padx=5, pady=10, sticky="w")
        
        # Кнопка збереження / редагування
        btn_save = tk.Button(
            input_frame, text="Зберегти / Змінити", bg="#319795", fg="white", 
            font=("Helvetica", 10, "bold"), bd=0, padx=10, pady=5, cursor="hand2", command=self.dodaty_vpravu
        )
        btn_save.grid(row=0, column=4, padx=15, pady=5, sticky="ew")

        # Кнопка видалення однієї вправи
        btn_delete_one = tk.Button(
            input_frame, text="Видалити вправу", bg="#4a5568", fg="white", 
            font=("Helvetica", 10, "bold"), bd=0, padx=10, pady=5, cursor="hand2", command=self.vydalyty_odnu_vpravu
        )
        btn_delete_one.grid(row=1, column=4, padx=15, pady=5, sticky="ew")
        
        # ---- НИЖНЯ ПАНЕЛЬ ----
        display_frame = tk.LabelFrame(
            root, text=" Список вправ на обраний день ", 
            font=("Helvetica", 11, "bold"), fg="#2b6cb0", bg="#ffffff", bd=2, relief="groove"
        )
        display_frame.pack(padx=20, fill="both", expand=True, pady=10)
        
        self.text_display = tk.Text(
            display_frame, font=("Courier New", 12), bg="#f7fafc", 
            fg="#2d3748", bd=1, relief="solid", padx=10, pady=10
        )
        self.text_display.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        
        btn_clear = tk.Button(
            display_frame, text="Очистити\nвесь день", bg="#e53e3e", fg="white",
            font=("Helvetica", 10, "bold"), bd=0, padx=10, pady=5, cursor="hand2", command=self.ochystyty_den
        )
        btn_clear.pack(side="right", padx=10, pady=10)
        
        self.on_day_change()

    def on_day_change(self, event=None):
        self.text_display.config(state="normal")
        self.text_display.delete("1.0", tk.END)
        
        obranyj_den = self.day_combobox.get()
        vpravy = self.kalendar.get(obranyj_den, [])
        
        if not vpravy:
            self.text_display.insert(tk.END, f"😴 {obranyj_den} — День відпочинку.\nНемає запланованих вправ.")
        else:
            self.text_display.insert(tk.END, f"📅 Вправи на {obranyj_den}:\n")
            self.text_display.insert(tk.END, "="*45 + "\n\n")
            for i, vp in enumerate(vpravy, 1):
                self.text_display.insert(
                    tk.END, f"  • {vp['nazva'].ljust(20)} | {vp['pidhody']} підходи по {vp['povtorenya']} разів\n"
                )
                
        self.text_display.config(state="disabled")

    def dodaty_vpravu(self):
        den = self.day_combobox.get()
        nazva = self.entry_nazva.get().strip()
        pidhody = self.entry_pidhody.get().strip()
        povtorenya = self.entry_povtorenya.get().strip()
        
        if not nazva or not pidhody or not povtorenya:
            messagebox.showerror("Помилка", "Будь ласка, заповніть всі поля!")
            return
            
        nova_vprava = {"nazva": nazva, "pidhody": pidhody, "povtorenya": povtorenya}
        
        istnue = False
        for vp in self.kalendar[den]:
            if vp["nazva"].lower() == nazva.lower():
                vp["pidhody"] = pidhody
                vp["povtorenya"] = povtorenya
                istnue = True
                break
                
        if not istnue:
            self.kalendar[den].append(nova_vprava)
            
        zberegty_danis(self.kalendar)
        self.on_day_change()
        
        self.entry_nazva.delete(0, tk.END)
        self.entry_pidhody.delete(0, tk.END)
        self.entry_povtorenya.delete(0, tk.END)
        messagebox.showinfo("Успіх", "Дані автоматично оновлено та збережено!")

    def vydalyty_odnu_vpravu(self):
        """Видаляє лише одну вправу за назвою"""
        den = self.day_combobox.get()
        nazva_dlya_vydalennya = self.entry_nazva.get().strip()
        
        if not nazva_dlya_vydalennya:
            messagebox.showerror("Помилка", "Введіть назву вправи у поле 'Вправа', яку хочете видалити!")
            return
            
        vpravy = self.kalendar[den]
        znajdeno = False
        
        for vp in vpravy:
            if vp["nazva"].lower() == nazva_dlya_vydalennya.lower():
                vpravy.remove(vp)
                znajdeno = True
                break
                
        if znajdeno:
            zberegty_danis(self.kalendar)
            self.on_day_change()
            self.entry_nazva.delete(0, tk.END)
            messagebox.showinfo("Успіх", f"Вправу '{nazva_dlya_vydalennya}' видалено!")
        else:
            messagebox.showerror("Помилка", f"Вправу '{nazva_dlya_vydalennya}' не знайдено у цей день.")

    def ochystyty_den(self):
        den = self.day_combobox.get()
        if messagebox.askyesno("Підтвердження", f"Зробити {den} днем відпочинку (видалити ВСІ вправи)?"):
            self.kalendar[den] = []
            zberegty_danis(self.kalendar)
            self.on_day_change()

if __name__ == "__main__":
    root = tk.Tk()
    app = WorkoutApp(root)
    root.mainloop()