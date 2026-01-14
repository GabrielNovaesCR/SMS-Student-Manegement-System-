from tkinter import ttk

class BaseTab(ttk.Frame):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.setup_ui()
    
    def setup_ui(self):
        pass
    
    def atualizar(self):
        pass