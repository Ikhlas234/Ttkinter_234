
import tkinter as tk
from tkinter import ttk

def hasil_prediksi():
    hasil_label.config(text="Prodi Pilihan Anda: Teknologi Informasi")

root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")
root.resizable(False, False)

judul = tk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", font=("Arial", 16, "bold"), pady=10)
judul.pack()

frame_input = tk.Frame(root)
frame_input.pack(pady=10)

entries = []
for i in range(1, 11):
    lbl = tk.Label(frame_input, text=f"Nilai Mata kuliah {i}:")
    lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")
    ent = tk.Entry(frame_input, width=10)
    ent.grid(row=i, column=1, padx=10, pady=5)
    entries.append(ent)

btn_prediksi = ttk.Button(root, text="Hasil Prediksi", command=hasil_prediksi)
btn_prediksi.pack(pady=20)

hasil_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="white")
hasil_label.pack(pady=10)

root.mainloop()
