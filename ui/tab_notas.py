import tkinter as tk
from tkinter import ttk, messagebox
from .base import BaseTab

class AbaNotas(BaseTab):
    def setup_ui(self):
        frame = ttk.Frame(self)
        frame.pack(padx=20, pady=20)

        ttk.Label(frame, text="Aluno:").grid(row=0, column=0, pady=5, sticky='e')
        self.combo_alunos = ttk.Combobox(frame, width=30, state="readonly")
        self.combo_alunos.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Disciplina:").grid(row=1, column=0, pady=5, sticky='e')
        self.combo_disc = ttk.Combobox(frame, width=30, state="readonly")
        self.combo_disc.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Nota 1:").grid(row=2, column=0, pady=5, sticky='e')
        self.entry_n1 = ttk.Entry(frame)
        self.entry_n1.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Nota 2:").grid(row=3, column=0, pady=5, sticky='e')
        self.entry_n2 = ttk.Entry(frame)
        self.entry_n2.grid(row=3, column=1, pady=5)

        ttk.Button(frame, text="Registrar", command=self.registrar).grid(row=4, column=0, columnspan=2, pady=20)

    def atualizar(self):
        self.combo_alunos['values'] = [f"{a['id']} - {a['nome']}" for a in self.db.get_alunos()]
        self.combo_disc['values'] = [f"{d['id']} - {d['nome']}" for d in self.db.get_disciplinas()]

    def registrar(self):
        try:
            a_id = int(self.combo_alunos.get().split(' - ')[0])
            d_id = int(self.combo_disc.get().split(' - ')[0])
            n1 = float(self.entry_n1.get())
            n2 = float(self.entry_n2.get())
            
            msg = self.db.registrar_nota(a_id, d_id, n1, n2)
            messagebox.showinfo("Sucesso", f"Notas {msg} com sucesso!")
            self.entry_n1.delete(0, tk.END); self.entry_n2.delete(0, tk.END)
        except (ValueError, IndexError):
            messagebox.showerror("Erro", "Verifique os campos selecionados e valores numéricos.")