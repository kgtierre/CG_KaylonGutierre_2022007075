# rasterizacao_circunferencias.py
import tkinter as tk
from tkinter import ttk, messagebox
import math

class RasterizadorCircunferencias:
    def __init__(self, root):
        self.root = root
        self.root.title("Rasterização de Circunferências - Trabalho CG")
        self.root.geometry("800x600")
        
        # Configurações
        self.largura_grid = 40
        self.altura_grid = 40
        self.tamanho_pixel = 12
        self.cor_grade = "lightgray"
        
        self.criar_interface()
        
    def criar_interface(self):
        # Título
        titulo = tk.Label(self.root, text="DCC703 - COMPUTAÇÃO GRÁFICA\nRasterização de Circunferências", 
                         font=('Arial', 14, 'bold'))
        titulo.pack(pady=10)
        
        # Frame principal
        frame_principal = ttk.Frame(self.root)
        frame_principal.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Canvas para o grid
        self.canvas = tk.Canvas(frame_principal, 
                               width=self.largura_grid * self.tamanho_pixel,
                               height=self.altura_grid * self.tamanho_pixel,
                               bg='white', relief='solid', bd=1)
        self.canvas.pack(side='left', padx=10)
        
        # Frame de controles
        frame_controles = ttk.Frame(frame_principal)
        frame_controles.pack(side='right', fill='y', padx=10)
        
        # Entrada de coordenadas
        ttk.Label(frame_controles, text="Parâmetros da Circunferência", 
                 font=('Arial', 11, 'bold')).pack(pady=5)
        
        frame_centro = ttk.Frame(frame_controles)
        frame_centro.pack(pady=5, fill='x')
        ttk.Label(frame_centro, text="Centro (xc, yc):").pack(side='left')
        self.entry_xc = ttk.Entry(frame_centro, width=5)
        self.entry_xc.pack(side='left', padx=5)
        self.entry_yc = ttk.Entry(frame_centro, width=5)
        self.entry_yc.pack(side='left', padx=5)
        
        frame_raio = ttk.Frame(frame_controles)
        frame_raio.pack(pady=5, fill='x')
        ttk.Label(frame_raio, text="Raio (r):").pack(side='left')
        self.entry_raio = ttk.Entry(frame_raio, width=10)
        self.entry_raio.pack(side='left', padx=5)
        
        # Algoritmos
        ttk.Label(frame_controles, text="Algoritmos de Rasterização", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        ttk.Button(frame_controles, text="Método Paramétrico\n         (Vermelho)", 
                  command=self.parametrico, width=25).pack(pady=3)
        ttk.Button(frame_controles, text="Incremental com Simetria\n               (Azul)", 
                  command=self.incremental_simetria, width=25).pack(pady=3)
        ttk.Button(frame_controles, text="Bresenham\n   (Verde)", 
                  command=self.bresenham, width=25).pack(pady=3)
        
        ttk.Label(frame_controles, text="Exemplos", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        exemplos = [
            ("Paramétrico: (15, 22), r=9", 15, 22, 9),
            ("Incremental: (8, 8), r=6", 8, 8, 6),
            ("Bresenham: (19, 19), r=17", 19, 19, 17),
            ("Raio Grande: (20, 20), r=15", 20, 20, 15)
        ]
        
        for texto, xc, yc, raio in exemplos:
            btn = ttk.Button(frame_controles, text=texto, 
                           command=lambda xc=xc, yc=yc, raio=raio: self.definir_exemplo(xc, yc, raio),
                           width=22)
            btn.pack(pady=2)
        
        # Botões de controle
        frame_botoes = ttk.Frame(frame_controles)
        frame_botoes.pack(pady=15)
        
        ttk.Button(frame_botoes, text="Limpar Grid", 
                  command=self.limpar_grid).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="Comparar Todos", 
                  command=self.comparar_todos).pack(side='left', padx=5)
        
        # Informações
        self.label_info = tk.Label(frame_controles, 
                                  font=('Arial', 9), wraplength=200, justify='left')
        self.label_info.pack(pady=10)
        
        # Desenhar grade inicial
        self.desenhar_grade()
    
    def desenhar_grade(self):
        """Desenha a grade 40x40 no canvas"""
        self.canvas.delete("all")
        
        # Desenha linhas verticais
        for x in range(0, self.largura_grid * self.tamanho_pixel, self.tamanho_pixel):
            self.canvas.create_line(x, 0, x, self.altura_grid * self.tamanho_pixel, 
                                  fill=self.cor_grade)
        
        # Desenha linhas horizontais
        for y in range(0, self.altura_grid * self.tamanho_pixel, self.tamanho_pixel):
            self.canvas.create_line(0, y, self.largura_grid * self.tamanho_pixel, y, 
                                  fill=self.cor_grade)
    
    def pintar_pixel(self, x, y, cor):
        """Pinta um pixel na posição (x,y) com a cor especificada"""
        if 0 <= x < self.largura_grid and 0 <= y < self.altura_grid:
            x1 = x * self.tamanho_pixel
            y1 = y * self.tamanho_pixel
            x2 = (x + 1) * self.tamanho_pixel
            y2 = (y + 1) * self.tamanho_pixel
            
            # Pinta o pixel com uma pequena margem para melhor visualização
            margem = 1
            self.canvas.create_rectangle(x1 + margem, y1 + margem, 
                                       x2 - margem, y2 - margem, 
                                       fill=cor, outline=cor)
    
    def obter_parametros(self):
        """Obtém os parâmetros dos campos de entrada"""
        try:
            xc = int(self.entry_xc.get())
            yc = int(self.entry_yc.get())
            raio = int(self.entry_raio.get())
            return xc, yc, raio
        except ValueError:
            messagebox.showerror("Erro", "Digite valores válidos!")
            return None
    
    # MÉTODO PARAMÉTRICO 
    def parametrico(self):
        """Método Paramétrico usando funções trigonométricas"""
        parametros = self.obter_parametros()
        if parametros is None:
            return
            
        xc, yc, raio = parametros
        self.label_info.config(text="Método Paramétrico:\nUsa funções trigonométricas")
        
        # Limpa apenas os pixels, mantém a grade
        self.limpar_pixels()
        
        # Implementação do método paramétrico 
        x = xc + raio
        y = yc
        
        for t in range(1, 360):
            self.pintar_pixel(round(x), round(y), "red")
            x = xc + raio * math.cos((math.pi * t) / 180)
            y = yc + raio * math.sin((math.pi * t) / 180)
    
    # MÉTODO INCREMENTAL COM SIMETRIA 
    def incremental_simetria(self):
        """Método Incremental com Simetria - 8 quadrantes"""
        parametros = self.obter_parametros()
        if parametros is None:
            return
            
        xc, yc, raio = parametros
        self.label_info.config(text="Método Incremental com Simetria:\nAproveita 8 quadrantes")
        
        self.limpar_pixels()
        
        # Implementação do método incremental com simetria 
        if raio == 0:
            return
            
        theta = 1 / raio
        ct = math.cos(theta)
        st = math.sin(theta)
        x = 0
        y = raio
        
        while y >= x:
            # Pintar os 8 pontos simétricos 
            self.pintar_pixel(round(xc + x), round(yc + y), "blue")
            self.pintar_pixel(round(xc - x), round(yc + y), "blue")
            self.pintar_pixel(round(xc + x), round(yc - y), "blue")
            self.pintar_pixel(round(xc - x), round(yc - y), "blue")
            self.pintar_pixel(round(xc + y), round(yc + x), "blue")
            self.pintar_pixel(round(xc - y), round(yc + x), "blue")
            self.pintar_pixel(round(xc + y), round(yc - x), "blue")
            self.pintar_pixel(round(xc - y), round(yc - x), "blue")
            
            # Calcular novos valores
            x_novo = x * ct - y * st
            y_novo = x * st + y * ct
            x, y = x_novo, y_novo
    
    # MÉTODO BRESENHAM 
    def bresenham(self):
        """Método de Bresenham para circunferências - apenas inteiros"""
        parametros = self.obter_parametros()
        if parametros is None:
            return
            
        xc, yc, raio = parametros
        self.label_info.config(text="Método Bresenham:\nApenas aritmética inteira")
        
        self.limpar_pixels()
        
        # Implementação do método de Bresenham 
        x = 0
        y = raio
        p = 1 - raio  # Parâmetro de decisão 
        
        while y >= x:  
            # Pintar os 8 pontos simétricos 
            self.pintar_pixel(round(xc + x), round(yc + y), "green")
            self.pintar_pixel(round(xc - x), round(yc + y), "green")
            self.pintar_pixel(round(xc + x), round(yc - y), "green")
            self.pintar_pixel(round(xc - x), round(yc - y), "green")
            self.pintar_pixel(round(xc + y), round(yc + x), "green")
            self.pintar_pixel(round(xc - y), round(yc + x), "green")
            self.pintar_pixel(round(xc + y), round(yc - x), "green")
            self.pintar_pixel(round(xc - y), round(yc - x), "green")
            
            # Atualizar parâmetros 
            if p >= 0:
                y = y - 1
                p = p + (2 * x) - (2 * y) + 5
                x = x + 1
            else:
                p = p + (2 * x) + 3
                x = x + 1
    
    def definir_exemplo(self, xc, yc, raio):
        """Define um exemplo pré-configurado"""
        self.entry_xc.delete(0, tk.END)
        self.entry_xc.insert(0, str(xc))
        self.entry_yc.delete(0, tk.END)
        self.entry_yc.insert(0, str(yc))
        self.entry_raio.delete(0, tk.END)
        self.entry_raio.insert(0, str(raio))
        
        self.label_info.config(text=f"Exemplo definido:\nCentro: ({xc},{yc})\nRaio: {raio}")
    
    def comparar_todos(self):
        """Executa todos os métodos para comparação"""
        parametros = self.obter_parametros()
        if parametros is None:
            return
            
        xc, yc, raio = parametros
        
        self.limpar_pixels()
        
        # Executa cada método com sua cor
        self.executar_parametrico_comparacao(xc, yc, raio)
        self.executar_incremental_comparacao(xc, yc, raio)
        self.executar_bresenham_comparacao(xc, yc, raio)
        
        self.label_info.config(text="Comparação completa:\nVermelho: Paramétrico\nAzul: Incremental\nVerde: Bresenham")
    
    def executar_parametrico_comparacao(self, xc, yc, raio):
        """Versão do paramétrico para comparação"""
        x = xc + raio
        y = yc
        for t in range(1, 360):
            self.pintar_pixel(round(x), round(y), "red")
            x = xc + raio * math.cos((math.pi * t) / 180)
            y = yc + raio * math.sin((math.pi * t) / 180)
    
    def executar_incremental_comparacao(self, xc, yc, raio):
        """Versão do incremental para comparação"""
        if raio == 0:
            return
            
        theta = 1 / raio
        ct = math.cos(theta)
        st = math.sin(theta)
        x = 0
        y = raio
        
        while y >= x:
            self.pintar_pixel(round(xc + x), round(yc + y), "blue")
            self.pintar_pixel(round(xc - x), round(yc + y), "blue")
            self.pintar_pixel(round(xc + x), round(yc - y), "blue")
            self.pintar_pixel(round(xc - x), round(yc - y), "blue")
            self.pintar_pixel(round(xc + y), round(yc + x), "blue")
            self.pintar_pixel(round(xc - y), round(yc + x), "blue")
            self.pintar_pixel(round(xc + y), round(yc - x), "blue")
            self.pintar_pixel(round(xc - y), round(yc - x), "blue")
            
            x_novo = x * ct - y * st
            y_novo = x * st + y * ct
            x, y = x_novo, y_novo
    
    def executar_bresenham_comparacao(self, xc, yc, raio):
        """Versão do Bresenham para comparação"""
        x = 0
        y = raio
        p = 1 - raio
        
        while y >= x:
            self.pintar_pixel(round(xc + x), round(yc + y), "green")
            self.pintar_pixel(round(xc - x), round(yc + y), "green")
            self.pintar_pixel(round(xc + x), round(yc - y), "green")
            self.pintar_pixel(round(xc - x), round(yc - y), "green")
            self.pintar_pixel(round(xc + y), round(yc + x), "green")
            self.pintar_pixel(round(xc - y), round(yc + x), "green")
            self.pintar_pixel(round(xc + y), round(yc - x), "green")
            self.pintar_pixel(round(xc - y), round(yc - x), "green")
            
            if p >= 0:
                y = y - 1
                p = p + (2 * x) - (2 * y) + 5
                x = x + 1
            else:
                p = p + (2 * x) + 3
                x = x + 1
    
    def limpar_pixels(self):
        """Limpa apenas os pixels, mantém a grade"""
        items = self.canvas.find_all()
        for item in items:
            if self.canvas.type(item) == "rectangle":
                self.canvas.delete(item)
    
    def limpar_grid(self):
        """Limpa completamente o grid e redesenha a grade"""
        self.desenhar_grade()
        self.label_info.config(text="Grid limpo")

if __name__ == "__main__":
    root = tk.Tk()
    app = RasterizadorCircunferencias(root)
    root.mainloop()