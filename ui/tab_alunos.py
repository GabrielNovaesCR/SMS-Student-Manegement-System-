import tkinter as tk
from tkinter import ttk, messagebox
from .base import BaseTab

class AbaAlunos(BaseTab):
    def setup_ui(self):
        frame_form = ttk.LabelFrame(self, text="Cadastro")
        frame_form.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_form, text="Nome:").pack(side="left", padx=5)
        self.entry_nome = ttk.Entry(frame_form)
        self.entry_nome.pack(side="left", padx=5, expand=True, fill="x")

        ttk.Label(frame_form, text="Nascimento (DD/MM/AAAA):").pack(side="left", padx=5)
        self.entry_nasc = ttk.Entry(frame_form, width=15)
        self.entry_nasc.pack(side="left", padx=5)
        
        # VINCULA O EVENTO DE DIGITAÇÃO À FUNÇÃO DE FORMATAÇÃO
        self.entry_nasc.bind('<KeyRelease>', self.formatar_data)

        ttk.Button(frame_form, text="Salvar", command=self.salvar).pack(side="left", padx=5)
        ttk.Button(frame_form, text="Excluir", command=self.excluir).pack(side="left", padx=5)

        self.tree = ttk.Treeview(self, columns=('id', 'nome', 'nasc'), show='headings')
        self.tree.heading('id', text='ID'); self.tree.column('id', width=50)
        self.tree.heading('nome', text='Nome')
        self.tree.heading('nasc', text='Nascimento')
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.ao_selecionar)

    def formatar_data(self, event):
        """Formata automaticamente a data inserindo /"""
        # Se a tecla for Backspace, não faz nada para permitir apagar
        if event.keysym.lower() == "backspace":
            return
        
        texto = self.entry_nasc.get()
        # Adiciona a primeira barra
        if len(texto) == 2:
            self.entry_nasc.insert(tk.END, "/")
        # Adiciona a segunda barra
        elif len(texto) == 5:
            self.entry_nasc.insert(tk.END, "/")
        # Limita o tamanho a 10 caracteres (DD/MM/AAAA)
        elif len(texto) > 10:
            self.entry_nasc.delete(10, tk.END)

    def atualizar(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for a in self.db.get_alunos():
            self.tree.insert('', tk.END, values=(a['id'], a['nome'], a['data_nascimento']))

    def ao_selecionar(self, event):
        sel = self.tree.selection()
        if sel:
            item = self.tree.item(sel)
            self.entry_nome.delete(0, tk.END); self.entry_nome.insert(0, item['values'][1])
            self.entry_nasc.delete(0, tk.END); self.entry_nasc.insert(0, str(item['values'][2]))

    def salvar(self):
        nome, nasc = self.entry_nome.get(), self.entry_nasc.get()
        if not nome: return
        
        sel = self.tree.selection()
        if sel:
            id_aluno = self.tree.item(sel)['values'][0]
            self.db.atualizar_aluno(id_aluno, nome, nasc)
            self.tree.selection_remove(sel)
        else:
            self.db.adicionar_aluno(nome, nasc)
        
        self.entry_nome.delete(0, tk.END); self.entry_nasc.delete(0, tk.END)
        self.atualizar()

    def excluir(self):
        sel = self.tree.selection()
        if not sel or not messagebox.askyesno("Confirmar", "Excluir aluno?"): return
        id_aluno = self.tree.item(sel)['values'][0]
        self.db.excluir_aluno(id_aluno)
        self.atualizar()