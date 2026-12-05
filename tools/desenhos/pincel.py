"""Pincel de pixel art para as fases do OverFlow.

Cada imagem é desenhada com formas simples (retângulo, círculo, linha,
polígono) numa grade de letras; "." é vazio. O resultado vira o campo
"pixels" de uma fase. Uso: veja fases_andar_40_39.py.
"""


class Img:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.g = [["."] * w for _ in range(h)]

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.g[y][x] = c
        return self

    def ret(self, x0, y0, x1, y1, c):
        """Retângulo cheio, cantos inclusivos."""
        for y in range(min(y0, y1), max(y0, y1) + 1):
            for x in range(min(x0, x1), max(x0, x1) + 1):
                self.px(x, y, c)
        return self

    def borda(self, x0, y0, x1, y1, c):
        """Contorno de retângulo."""
        for x in range(x0, x1 + 1):
            self.px(x, y0, c)
            self.px(x, y1, c)
        for y in range(y0, y1 + 1):
            self.px(x0, y, c)
            self.px(x1, y, c)
        return self

    def circ(self, cx, cy, r, c, cheio=True, esp=1.0):
        for y in range(self.h):
            for x in range(self.w):
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                if (cheio and d <= r + 0.3) or (not cheio and abs(d - r) <= esp * 0.6):
                    self.px(x, y, c)
        return self

    def elipse(self, cx, cy, rx, ry, c):
        for y in range(self.h):
            for x in range(self.w):
                if ((x - cx) / (rx + 0.3)) ** 2 + ((y - cy) / (ry + 0.3)) ** 2 <= 1.0:
                    self.px(x, y, c)
        return self

    def linha(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy
        return self

    def poli(self, pts, c):
        """Polígono cheio (regra par-ímpar no centro do pixel)."""
        n = len(pts)
        for y in range(self.h):
            for x in range(self.w):
                px, py = x + 0.5, y + 0.5
                dentro = False
                j = n - 1
                for i in range(n):
                    xi, yi = pts[i]
                    xj, yj = pts[j]
                    if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi + 1e-9) + xi:
                        dentro = not dentro
                    j = i
                if dentro:
                    self.px(x, y, c)
        return self

    def apaga(self, x0, y0, x1, y1):
        return self.ret(x0, y0, x1, y1, ".")

    def troca(self, de, para):
        for y in range(self.h):
            for x in range(self.w):
                if self.g[y][x] == de:
                    self.g[y][x] = para
        return self

    def linhas(self):
        return ["".join(r) for r in self.g]

    def cores_usadas(self):
        return sorted({c for r in self.g for c in r if c != "."})
