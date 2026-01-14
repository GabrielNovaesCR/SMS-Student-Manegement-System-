import tkinter as tk
from tkinter import ttk, messagebox
from .base import BaseTab

class AbaDisciplinas(BaseTab):
    def setup_ui(self):
        # Usei padx e pady maiores para dar uma aparência "arejada"
        frame_form = ttk.LabelFrame(self, text="Gerenciar Disciplina")
        frame_form.pack(fill="x", padx=20, pady=15)

        # Grid layout dentro do frame para melhor alinhamento
        frame_conteudo = ttk.Frame(frame_form)
        frame_conteudo.pack(padx=10, pady=10, fill="x")

        ttk.Label(frame_conteudo, text="Nome da Matéria:").grid(row=0, column=0, padx=5, sticky="w")
        self.entry_nome = ttk.Entry(frame_conteudo)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(frame_conteudo, text="Código (Sigla):").grid(row=0, column=2, padx=5, sticky="w")
        self.entry_cod = ttk.Entry(frame_conteudo, width=15)
        self.entry_cod.grid(row=0, column=3, padx=5, pady=5, sticky="w")

        # Configura o grid para esticar o campo nome
        frame_conteudo.columnconfigure(1, weight=1)

        # Botões
        frame_botoes = ttk.Frame(frame_form)
        frame_botoes.pack(fill="x", padx=10, pady=5)
        
        ttk.Button(frame_botoes, text="Salvar Dados", command=self.salvar).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Excluir Selecionado", command=self.excluir).pack(side="left", padx=5)

        # Tabela
        self.tree = ttk.Treeview(self, columns=('id', 'nome', 'cod'), show='headings')
        self.tree.heading('id', text='ID'); self.tree.column('id', width=60, anchor="center")
        self.tree.heading('nome', text='Nome da Disciplina'); self.tree.column('nome', width=300)
        self.tree.heading('cod', text='Código'); self.tree.column('cod', width=100, anchor="center")
        
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.ao_selecionar)

    def atualizar(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for d in self.db.get_disciplinas():
            self.tree.insert('', tk.END, values=(d['id'], d['nome'], d['codigo']))

    def ao_selecionar(self, event):
        sel = self.tree.selection()
        if sel:
            item = self.tree.item(sel)
            self.entry_nome.delete(0, tk.END); self.entry_nome.insert(0, item['values'][1])
            self.entry_cod.delete(0, tk.END); self.entry_cod.insert(0, str(item['values'][2]))

    def salvar(self):
        nome, cod = self.entry_nome.get(), self.entry_cod.get()
        if not nome or not cod:
            messagebox.showwarning("Atenção", "Preencha o Nome e o Código.")
            return

        try:
            sel = self.tree.selection()
            if sel:
                # Atualizar
                id_d = self.tree.item(sel)['values'][0]
                self.db.atualizar_disciplina(id_d, nome, cod)
                self.tree.selection_remove(sel)
                messagebox.showinfo("Sucesso", "Disciplina atualizada!")
            else:
                # Adicionar
                self.db.adicionar_disciplina(nome, cod)
                messagebox.showinfo("Sucesso", "Disciplina cadastrada!")
            
            # Limpa campos apenas se deu certo
            self.entry_nome.delete(0, tk.END)
            self.entry_cod.delete(0, tk.END)
            self.atualizar()

        except ValueError as erro:
            # AQUI CAPTURAMOS O ERRO DE DUPLICIDADE
            messagebox.showerror("Erro de Cadastro", str(erro))

    def excluir(self):
        sel = self.tree.selection()
        if not sel: return
        
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir esta disciplina?"):
            id_d = self.tree.item(sel)['values'][0]
            self.db.excluir_disciplina(id_d)
            self.entry_nome.delete(0, tk.END)
            self.entry_cod.delete(0, tk.END)
            self.atualizar()