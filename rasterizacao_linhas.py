import tkinter as tk
from tkinter import ttk, messagebox
import math

class RasterizadorLinhas:
    def __init__(self, root):
        self.root = root
        self.root.title("Rasterização de Linhas - Trabalho CG")
        self.root.geometry("800x600")
        
        self.largura_grid = 40
        self.altura_grid = 40
        self.tamanho_pixel = 12
        self.cor_grade = "lightgray"
        
        self.criar_interface()
        
    def criar_interface(self):
        titulo = tk.Label(self.root, text="DCC703 - COMPUTAÇÃO GRÁFICA\nRasterização de Linhas", 
                         font=('Arial', 14, 'bold'))
        titulo.pack(pady=10)
        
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
        ttk.Label(frame_controles, text="Coordenadas da Linha", 
                 font=('Arial', 11, 'bold')).pack(pady=5)
        
        frame_ponto1 = ttk.Frame(frame_controles)
        frame_ponto1.pack(pady=5, fill='x')
        ttk.Label(frame_ponto1, text="Ponto 1 (x1, y1):").pack(side='left')
        self.entry_x1 = ttk.Entry(frame_ponto1, width=5)
        self.entry_x1.pack(side='left', padx=5)
        self.entry_y1 = ttk.Entry(frame_ponto1, width=5)
        self.entry_y1.pack(side='left', padx=5)
        
        frame_ponto2 = ttk.Frame(frame_controles)
        frame_ponto2.pack(pady=5, fill='x')
        ttk.Label(frame_ponto2, text="Ponto 2 (x2, y2):").pack(side='left')
        self.entry_x2 = ttk.Entry(frame_ponto2, width=5)
        self.entry_x2.pack(side='left', padx=5)
        self.entry_y2 = ttk.Entry(frame_ponto2, width=5)
        self.entry_y2.pack(side='left', padx=5)
        
        # Algoritmos
        ttk.Label(frame_controles, text="Algoritmos de Rasterização", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        ttk.Button(frame_controles, text="Método Analítico\n     (Vermelho)", 
                  command=self.analitico, width=25).pack(pady=3)
        ttk.Button(frame_controles, text="Método DDA\n    (Verde)", 
                  command=self.dda, width=25).pack(pady=3)
        ttk.Button(frame_controles, text="Método Bresenham\n           (Azul)", 
                  command=self.bresenham, width=25).pack(pady=3)
        
        # Exemplos
        ttk.Label(frame_controles, text="Exemplos", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        exemplos = [
            ("(2,3)→(18,15)", 2, 3, 18, 15),
            ("(2,10)→(25,10)", 2, 10, 25, 10),
            ("(5,17)→(5,30)", 5, 17, 5, 30),
            ("(2,3)→(5,30)", 2, 3, 5, 30)
        ]
        
        for texto, x1, y1, x2, y2 in exemplos:
            btn = ttk.Button(frame_controles, text=texto, 
                           command=lambda x1=x1, y1=y1, x2=x2, y2=y2: self.definir_exemplo(x1, y1, x2, y2),
                           width=20)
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
    
    def obter_coordenadas(self):
        """Obtém as coordenadas dos campos de entrada"""
        try:
            x1 = int(self.entry_x1.get())
            y1 = int(self.entry_y1.get())
            x2 = int(self.entry_x2.get())
            y2 = int(self.entry_y2.get())
            return x1, y1, x2, y2
        except ValueError:
            messagebox.showerror("Erro", "Digite coordenadas válidas!")
            return None
    
    # ALGORITMO ANALÍTICO 
    def analitico(self):
        """Método Analítico baseado na equação da reta y = mx + b"""
        coords = self.obter_coordenadas()
        if coords is None:
            return
            
        x1, y1, x2, y2 = coords
        self.label_info.config(text="Método Analítico:\nBaseado em y = mx + b")
        
        # Limpa apenas os pixels, mantém a grade
        self.limpar_pixels()
        
        # Implementação do método analítico
        if x1 == x2:  # Linha vertical
            for y in range(min(y1, y2), max(y1, y2) + 1):
                self.pintar_pixel(x1, y, "red")
        else:
            if x2 < x1:
                x1, x2, y1, y2 = x2, x1, y2, y1
            
            m = (y2 - y1) / (x2 - x1)
            b = y2 - m * x2
            
            for x in range(x1, x2 + 1):
                y = round(m * x + b)
                self.pintar_pixel(x, y, "red")
    
    # ALGORITMO DDA 
        if x2 < x1:
            x1, x2, y1, y2 = x2, x1, y2, y1
        
        dx = x2 - x1
        dy = y2 - y1
        
        if abs(dx) > abs(dy):
            incremento = dy / dx
            y = y1
            for x in range(x1, x2 + 1):
                self.pintar_pixel(x, round(y), "green")
                y += incremento
        else:
            incremento = dx / dy
            x = x1
            for y in range(y1, y2 + 1):
                self.pintar_pixel(round(x), y, "green")
                x += incremento
    
    # ALGORITMO BRESENHAM 
    def bresenham(self):
        deltax = abs(x2 - x1)
        deltay = abs(y2 - y1)
        eixo = deltay > deltax
        
        if eixo:
            x1, y1 = y1, x1
            x2, y2 = y2, x2
            deltax, deltay = deltay, deltax
        
        if x1 > x2:
            x1, y1, x2, y2 = x2, y2, x1, y1
        
        p = 2 * deltay - deltax
        y = y1
        y_inc = 1 if y2 > y1 else -1
        
        for x in range(x1, x2 + 1):
            if eixo:
                self.pintar_pixel(y, x, "blue")
            else:
                self.pintar_pixel(x, y, "blue")
            
            if p >= 0:
                y += y_inc
                p -= 2 * deltax
            p += 2 * deltay
    
    def definir_exemplo(self, x1, y1, x2, y2):
        """Define um exemplo pré-configurado"""
        self.entry_x1.delete(0, tk.END)
        self.entry_x1.insert(0, str(x1))
        self.entry_y1.delete(0, tk.END)
        self.entry_y1.insert(0, str(y1))
        self.entry_x2.delete(0, tk.END)
        self.entry_x2.insert(0, str(x2))
        self.entry_y2.delete(0, tk.END)
        self.entry_y2.insert(0, str(y2))
        
        self.label_info.config(text=f"Exemplo definido:\n({x1},{y1}) → ({x2},{y2})")
    
    def comparar_todos(self):
        """Executa todos os métodos para comparação"""
        coords = self.obter_coordenadas()
        if coords is None:
            return
            
        x1, y1, x2, y2 = coords
        
        self.limpar_pixels()
        
        # Executa cada método com sua cor
        self.executar_analitico_comparacao(x1, y1, x2, y2)
        self.executar_dda_comparacao(x1, y1, x2, y2)
        self.executar_bresenham_comparacao(x1, y1, x2, y2)
        
        self.label_info.config(text="Comparação completa:\nVermelho: Analítico\nVerde: DDA\nAzul: Bresenham")
    
    def executar_analitico_comparacao(self, x1, y1, x2, y2):
        """Versão do analítico para comparação"""
        if x1 == x2:
            for y in range(min(y1, y2), max(y1, y2) + 1):
                self.pintar_pixel(x1, y, "red")
        else:
            if x2 < x1:
                x1, x2, y1, y2 = x2, x1, y2, y1
            m = (y2 - y1) / (x2 - x1)
            b = y2 - m * x2
            for x in range(x1, x2 + 1):
                y = round(m * x + b)
                self.pintar_pixel(x, y, "red")
    
    def executar_dda_comparacao(self, x1, y1, x2, y2):
        """Versão do DDA para comparação"""
        if x2 < x1:
            x1, x2, y1, y2 = x2, x1, y2, y1
        dx = x2 - x1
        dy = y2 - y1
        if abs(dx) > abs(dy):
            incremento = dy / dx
            y = y1
            for x in range(x1, x2 + 1):
                self.pintar_pixel(x, round(y), "green")
                y += incremento
        else:
            incremento = dx / dy
            x = x1
            for y in range(y1, y2 + 1):
                self.pintar_pixel(round(x), y, "green")
                x += incremento
    
    def executar_bresenham_comparacao(self, x1, y1, x2, y2):
        """Versão do Bresenham para comparação"""
        deltax = abs(x2 - x1)
        deltay = abs(y2 - y1)
        eixo = deltay > deltax
        if eixo:
            x1, y1 = y1, x1
            x2, y2 = y2, x2
            deltax, deltay = deltay, deltax
        if x1 > x2:
            x1, y1, x2, y2 = x2, y2, x1, y1
        p = 2 * deltay - deltax
        y = y1
        y_inc = 1 if y2 > y1 else -1
        for x in range(x1, x2 + 1):
            if eixo:
                self.pintar_pixel(y, x, "blue")
            else:
                self.pintar_pixel(x, y, "blue")
            if p >= 0:
                y += y_inc
                p -= 2 * deltax
            p += 2 * deltay
    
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
    app = RasterizadorLinhas(root)
    root.mainloop()