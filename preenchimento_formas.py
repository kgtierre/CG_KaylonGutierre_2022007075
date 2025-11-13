# preenchimento_formas.py
import tkinter as tk
from tkinter import ttk, messagebox
import math
from collections import deque

class PreenchimentoFormas:
    def __init__(self, root):
        self.root = root
        self.root.title("Preenchimento de Formas - Trabalho CG")
        self.root.geometry("900x700")
        
        # Configurações
        self.largura_grid = 40
        self.altura_grid = 40
        self.tamanho_pixel = 12
        self.cor_grade = "lightgray"
        self.cor_fundo = "white"
        
        # Polígonos do relatório
        self.poligono1 = [(10, 10, 28, 18), (10, 10, 2, 15), (9, 18, 2, 15), 
                         (9, 18, 3, 24), (25, 21, 28, 18), (25, 21, 3, 24)]
        
        self.poligono2 = [(3, 10, 7, 20), (23, 19, 7, 20), (23, 19, 23, 15),
                         (17, 16, 23, 15), (17, 16, 18, 23), (33, 18, 18, 23),
                         (33, 18, 32, 9), (17, 5, 32, 9), (17, 5, 3, 10)]
        
        self.criar_interface()
        
    def criar_interface(self):
        # Título
        titulo = tk.Label(self.root, text="DCC703 - COMPUTAÇÃO GRÁFICA\nPreenchimento de Formas", 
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
        
        # Algoritmos de Preenchimento
        ttk.Label(frame_controles, text="Algoritmos de Preenchimento", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        ttk.Button(frame_controles, text="1. Flood Fill (Azul)", 
                  command=self.ativar_flood_fill, width=25).pack(pady=3)
        ttk.Button(frame_controles, text="2. Varredura (Vermelho)", 
                  command=self.ativar_varredura, width=25).pack(pady=3)
        
        # Formas do relatório
        ttk.Label(frame_controles, text="Formas do Relatório", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        formas = [
            ("Circunferência", self.desenhar_circulo),
            ("Retângulo", self.desenhar_retangulo),
            ("Forma A", self.desenhar_forma_a),
            ("Forma B", self.desenhar_forma_b)
        ]
        
        for texto, comando in formas:
            btn = ttk.Button(frame_controles, text=texto, 
                           command=comando, width=20)
            btn.pack(pady=2)
        
        # Exemplos de preenchimento
        ttk.Label(frame_controles, text="Exemplos de Preenchimento", 
                 font=('Arial', 11, 'bold')).pack(pady=10)
        
        exemplos = [
            ("Circ: Flood(19,19)", lambda: self.flood_fill(19, 19, "white", "blue")),
            ("Circ: Varredura", lambda: self.varredura_circulo(19, 19, 17, "red")),
            ("Ret: Flood(8,8)", lambda: self.flood_fill(8, 8, "white", "blue")),
            ("Ret: Varredura", lambda: self.varredura_retangulo(5, 5, 15, 10, "red")),
            ("Forma A: Flood", lambda: self.flood_fill(15, 15, "white", "blue")),
            ("Forma A: Varredura", lambda: self.varredura(self.poligono1, "red")),
            ("Forma B: Flood", lambda: self.flood_fill(15, 12, "white", "blue")),
            ("Forma B: Varredura", lambda: self.varredura(self.poligono2, "red"))
        ]
        
        for texto, comando in exemplos:
            btn = ttk.Button(frame_controles, text=texto, 
                           command=comando, width=20)
            btn.pack(pady=1)
        
        # Botões de controle
        frame_botoes = ttk.Frame(frame_controles)
        frame_botoes.pack(pady=15)
        
        ttk.Button(frame_botoes, text="Limpar Tudo", 
                  command=self.limpar_tudo).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="Ajuda", 
                  command=self.mostrar_ajuda).pack(side='left', padx=5)
        
        # Informações
        self.label_info = tk.Label(frame_controles, 
                                  text="1. Selecione uma forma\n2. Use Flood Fill ou Varredura\n3. Clique no canvas para Flood Fill",
                                  font=('Arial', 9), wraplength=200, justify='left')
        self.label_info.pack(pady=10)
        
        # Estado
        self.modo_flood_fill = False
        
        # Bind events
        self.canvas.bind("<Button-1>", self.canvas_click)
        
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
    
    def get_pixel_color(self, x, y):
        """Obtém a cor de um pixel específico"""
        items = self.canvas.find_overlapping(
            x * self.tamanho_pixel, y * self.tamanho_pixel,
            (x + 1) * self.tamanho_pixel, (y + 1) * self.tamanho_pixel
        )
        
        if items:
            for item in items:
                if self.canvas.type(item) == "rectangle":
                    return self.canvas.itemcget(item, "fill")
        return self.cor_fundo
    
    # MÉTODOS DE DESENHO DE FORMAS
    def desenhar_circulo(self):
        """Desenha a circunferência do relatório"""
        self.limpar_tudo()
        self.circ_bresenham(19, 19, 17, "green")
        self.label_info.config(text="Circunferência desenhada\nCentro: (19,19), Raio: 17")
    
    def desenhar_retangulo(self):
        """Desenha o retângulo do relatório"""
        self.limpar_tudo()
        self.bresenham(5, 5, 15, 5, "black")
        self.bresenham(5, 10, 15, 10, "black")
        self.bresenham(5, 5, 5, 10, "black")
        self.bresenham(15, 5, 15, 10, "black")
        self.label_info.config(text="Retângulo desenhado\n(5,5) a (15,10)")
    
    def desenhar_forma_a(self):
        """Desenha a Forma A do relatório"""
        self.limpar_tudo()
        for linha in self.poligono1:
            self.bresenham(linha[0], linha[1], linha[2], linha[3], "black")
        self.label_info.config(text="Forma A desenhada\n6 linhas conectadas")
    
    def desenhar_forma_b(self):
        """Desenha a Forma B do relatório"""
        self.limpar_tudo()
        for linha in self.poligono2:
            self.bresenham(linha[0], linha[1], linha[2], linha[3], "black")
        self.label_info.config(text="Forma B desenhada\n9 linhas conectadas")
    
    # ALGORITMOS DE PREENCHIMENTO
    def ativar_flood_fill(self):
        """Ativa o modo Flood Fill"""
        self.modo_flood_fill = True
        self.label_info.config(text="Modo Flood Fill ativado\nClique em uma área para preencher")
    
    def ativar_varredura(self):
        """Desativa o modo Flood Fill"""
        self.modo_flood_fill = False
        self.label_info.config(text="Modo Varredura\nSelecione uma forma e use os botões")
    
    def canvas_click(self, event):
        """Handle click no canvas para Flood Fill"""
        if self.modo_flood_fill:
            x = event.x // self.tamanho_pixel
            y = event.y // self.tamanho_pixel
            
            cor_alvo = self.get_pixel_color(x, y)
            if cor_alvo == self.cor_fundo or cor_alvo == self.cor_grade:
                self.flood_fill(x, y, cor_alvo, "blue")
                self.label_info.config(text=f"Flood Fill aplicado em ({x},{y})")
    
    # FLOOD FILL 
    def flood_fill(self, x, y, cor_alvo, nova_cor):
        """Algoritmo Flood Fill - versão iterativa para evitar recursion depth"""
        if not (0 <= x < self.largura_grid and 0 <= y < self.altura_grid):
            return
        
        # Usa fila para versão iterativa (evita problemas de recursão)
        fila = deque()
        fila.append((x, y))
        visitados = set()
        
        while fila:
            cx, cy = fila.popleft()
            
            if (cx, cy) in visitados:
                continue
            visitados.add((cx, cy))
            
            if not (0 <= cx < self.largura_grid and 0 <= cy < self.altura_grid):
                continue
            
            cor_atual = self.get_pixel_color(cx, cy)
            
            if cor_atual == cor_alvo:
                self.pintar_pixel(cx, cy, nova_cor)
                
                # Adiciona vizinhos
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nx, ny = cx + dx, cy + dy
                    if (nx, ny) not in visitados:
                        fila.append((nx, ny))
    
    # VARREdura de CÍRCULO 
    def varredura_circulo(self, xc, yc, r, cor):
        """Varredura para círculo"""
        y = yc - r
        while yc - r <= y <= yc + r:
            try:
                x1 = round(xc - math.sqrt(r**2 - (y - yc)**2))
                x2 = round(xc + math.sqrt(r**2 - (y - yc)**2))
                for x in range(x1 + 1, x2):
                    self.pintar_pixel(x, y, cor)
            except ValueError:
                pass  # Ignora valores fora do domínio
            y += 1
    
    # VARREdura de RETÂNGULO 
    def varredura_retangulo(self, x1, y1, x2, y2, cor):
        """Varredura para retângulo"""
        cor_borda = self.get_pixel_color(x1, y1)
        
        for y in range(y1 + 1, y2):
            for x in range(x1 + 1, x2):
                cor_atual = self.get_pixel_color(x, y)
                if cor_atual != cor_borda:
                    self.pintar_pixel(x, y, cor)
    
    # VARREdura GERAL 
    def calcular_intersecoes(self, poligono, y_scan):
        """Calcula interseções com as linhas do polígono"""
        intersecoes = []
        for linha in poligono:
            x1, y1, x2, y2 = linha
            if y1 != y2 and min(y1, y2) <= y_scan < max(y1, y2):
                try:
                    x_intersecao = x1 + (y_scan - y1) * (x2 - x1) / (y2 - y1)
                    intersecoes.append(round(x_intersecao))
                except ZeroDivisionError:
                    pass
        return sorted(intersecoes)
    
    def varredura(self, poligono, cor):
        """Algoritmo de varredura geral para polígonos"""
        todos_y = []
        for linha in poligono:
            todos_y.extend([linha[1], linha[3]])
        
        ymin = min(todos_y)
        ymax = max(todos_y)
        
        for y_scan in range(ymin, ymax + 1):
            intersecoes = self.calcular_intersecoes(poligono, y_scan)
            
            # Preencher entre pares de interseções
            for i in range(0, len(intersecoes), 2):
                if i + 1 < len(intersecoes):
                    x_inicio = min(intersecoes[i], intersecoes[i + 1])
                    x_fim = max(intersecoes[i], intersecoes[i + 1])
                    for x in range(x_inicio, x_fim + 1):
                        self.pintar_pixel(x, y_scan, cor)
    
    # ALGORITMOS AUXILIARES 
    def bresenham(self, x1, y1, x2, y2, cor):
        """Algoritmo de Bresenham para linhas"""
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        
        x, y = x1, y1
        
        if dx > dy:
            err = dx / 2.0
            while x != x2:
                self.pintar_pixel(x, y, cor)
                err -= dy
                if err < 0:
                    y += sy
                    err += dx
                x += sx
        else:
            err = dy / 2.0
            while y != y2:
                self.pintar_pixel(x, y, cor)
                err -= dx
                if err < 0:
                    x += sx
                    err += dy
                y += sy
        
        self.pintar_pixel(x2, y2, cor)
    
    def circ_bresenham(self, xc, yc, r, cor):
        """Algoritmo de Bresenham para circunferências"""
        x = 0
        y = r
        p = 1 - r
        
        while y >= x:
            # Pintar os 8 pontos simétricos
            self.pintar_pixel(xc + x, yc + y, cor)
            self.pintar_pixel(xc - x, yc + y, cor)
            self.pintar_pixel(xc + x, yc - y, cor)
            self.pintar_pixel(xc - x, yc - y, cor)
            self.pintar_pixel(xc + y, yc + x, cor)
            self.pintar_pixel(xc - y, yc + x, cor)
            self.pintar_pixel(xc + y, yc - x, cor)
            self.pintar_pixel(xc - y, yc - x, cor)
            
            if p >= 0:
                y -= 1
                p = p + (2 * x) - (2 * y) + 5
                x += 1
            else:
                p = p + (2 * x) + 3
                x += 1
    
    def limpar_tudo(self):
        """Limpa completamente o grid"""
        self.desenhar_grade()
        self.modo_flood_fill = False
        self.label_info.config(text="Grid limpo\nSelecione uma forma para começar")
    
    def mostrar_ajuda(self):
        """Mostra instruções de uso"""
        ajuda = """
INSTRUÇÕES:

1. Selecione uma forma para desenhar
   - Circunferência, Retângulo, Forma A ou Forma B

2. Escolha o método de preenchimento:
   - Flood Fill: Clique em uma área interna
   - Varredura: Use os botões de exemplo

3. Para Flood Fill:
   - Ative o modo "Flood Fill"
   - Clique em uma área interna da forma
   - A área será preenchida de azul

4. Para Varredura:
   - Use os botões específicos para cada forma
   - O preenchimento será em vermelho
        """
        messagebox.showinfo("Ajuda", ajuda)

if __name__ == "__main__":
    root = tk.Tk()
    app = PreenchimentoFormas(root)
    root.mainloop()