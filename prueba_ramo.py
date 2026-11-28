import tkinter as tk
import math
import random
import time
# Crear la ventana
ventana = tk.Tk()
ventana.title("Nuestra ramo")
lienzo = tk.Canvas (ventana, width=900, height=750,
                    bg="#101323", highlightthickness=0)
lienzo.pack()
puntos=[]
def flor (cx, cy, cz, R, color, centro):
    n = 8 # número de petalos
    for k in range(n):
        ang = k * 2 * math.pi / n
        for i in range(1, 11):
            t = i / 10 
            ancho = 0.3 * R * math.sin(math.pi * t ) ** 0.5 # pétalo ovalado
            for j in range(-3, 4):
                o = ancho * j / 3
                u = R * (0.1 + 0.9 * t)
                x = u * math.cos(ang) - o * math.sin(ang)
                y = u * math.sin(ang) + o * math.cos(ang)
                puntos.append((cx + x, cy + y, cz + y * 0.5, color))
    # centro: dos anillos de color 
    for r in (0.0, 0.1 * R, 0.2 * R, 0.3 * R):
        pasos = 1 if r == 0 else int(r * 25)
        for m in range(pasos):
            a = m * 2 * math.pi / pasos
            y = r * math.sin(a)
            puntos.append((cx + r * math.cos(a), cy + y, 
                           cz + y * 0.5 + 0.3, centro))
    # tallo
    for i in range(40):
         t = i / 40
         puntos.append((cx * (1 - t) ** 3,
                        cy + (-9 -cy) * t,
                        cz * (1 - t) ** 3,
                        "#4CAF50"))
flor(-2.5, 5, 1, 3.2, "#FF9ECF", "#FFD84D")
flor(2.5, 5.5, -1, 3, "#FFFFFF", "#FFD84D")
flor(7, 5, 0.5, 2.8, "#FF3B30", "#8B4513")
flor(-5.5, 3, 0, 2.6, "#FF9F1C", "#8B4513")
flor(5.5, 2, 2, 2.8, "#FFE14D", "#8B4513")
def lirio(cx, cy, cz, R, color, centro):
    # 6 pétalos: 3 grandes y 3 pequeños, en punta
    for k in range(6):
        ang = k * math.pi / 3
        largo = R if k % 2 == 0 else R * 0.75
        for i in range(1, 14):
            t = i / 13
            ancho = 0.9 * math.sin(math.pi * t ) + 0.15
            for j in range(-2, 3):
                o = ancho * j / 2
                u = largo * t
                x = u * math.cos(ang) - o * math.sin(ang)
                v = u * math.sin(ang) + o * math.cos(ang)
                # los pétalos se curvan hacia arriba 
                puntos.append((cx + x, cy + v * 0.6 + t * t * 0.8, 
                               cz + v * 0.8, color))
    # estambres (palitos del centro)
    for k in range(5):
        a = k * 2 * math.pi / 5
        for i in range(8):
            t = i / 8
            puntos.append((cx + 0.8 * t * math.cos(a), cy + 0.5 + t,
                           cz + 0.8 * t * math.sin(a), centro))
    # tallo hasta el cuello 
    for i in range(40):
        t = i / 40
        puntos.append((cx * (1 - t), cy + (-9 - cy) * t,
                       cz * (1 - t),"#4CAF50"))
lirio(0, 8, 0, 4.5, "#FFFFFF", "#FF9F1C")
#- - - - - - - ROSA - - - - - - - - - 
def rosa(cx, cy, cz, R, tono):
    N = 38                                             # número de pétalos
    for i in range(N):
        s = i / (N - 1)                                # 0 = pétalo de fuera, 1 = centro
        alfa = math.radians(112 - 108 * s ** 0.8)      # altura del pétalo en la cupula
        giro = i * 2.4                                 # cada pétalo gira: espiral
        w = 1.05 - 0.65 * s                            # los de dentro son más pequeños 
        for fila in range(3):                          # borde claro, medio y sombra
            a = alfa + fila * 0.13 * (1 - 0.5 * s)
            for k in range(-4, 5):
                d = k / 4
                t = giro + d * w / (math.sin(a) + 0.35)
                borde = 1 - d * d
                rad = R * (1 + 0.16 * borde * (1 if fila == 0 else 0.3)) * (0.98 - 0.12 * fila)
                x = rad * math.sin(a) * math.cos(t)
                y = R * 0.95 * math.cos(a) * (1 + 0.10 * borde * (fila == 0))
                z = rad * math.sin(a) * math.sin(t)
                col = tono[3] if fila == 0 else tono[2] if fila == 1 else tono[0]
                if fila == 0 and abs(d) > 0.75:
                    col = tono[2]
                puntos.append((cx + x,
                               cy + y,
                               cz + z,
                               col))
    for i in range(40):
        t = i / 40
        puntos.append((cx * (1 -t) ** 3, cy + (-9 - cy) * t,
                       cz * (1 - t) ** 3, "#4CAF50"))
rosa(-3.0, 3.5, 0.0, 1.9, ["#6E0A1E", "#A50E2C", "#CE1239", "#F04565"])
def hoja(fi, largo, color):
    dx, dz = math.cos(fi), math.sin(fi) #hacia donde apunta 
    for i in range(16):
        t = i / 16
        ancho = 1.5 * math.sin(math.pi * t) #estrecha en las puntas
        for j in range(-2, 3):
            o = ancho * j / 2
            puntos.append((dx * largo * t - dz * o, 
                           -1 + 2 * t,
                           dz * largo * t + dx * o,
                           color))
#- - - - - - - - HOJAS QUE CAEN NATURALMENTE - - - - - - - -
def hoja_cono(fi, largo, ancho_max, caida, color):
    dx, dz = math.cos(fi), math.sin(fi)
    for i in range(20):
        t = i / 19
        fuera = 3.8 + 0.55 * largo * t * (1 - 0.35 * t)    
        arriba = 1.0 + 2.0 * t - caida * t * t           
        ancho = ancho_max * math.sin(math.pi * t ** 0.7) ** 0.8  # punta fina
        for j in range(-3, 4):
            o = ancho * j / 3
            c = "#5DBB3A" if j == 0 else color       # nervio central
            puntos.append((fuera * dx - dz * o, 
                           arriba - abs(o) * 0.3,     # los bordes cuelgan
                           fuera * dz + dx * o,
                           c))
# (ángulo, largo, ancho, caída): cada hoja distinta
HOJAS = [(0.2, 6.0, 2.0, 4.2),
         (1.1, 4.5, 1.8, 5.0),
         (2.0, 5.5, 2.0, 3.8),
         (3.3, 4.8, 1.8, 4.6),
         (4.2, 6.2, 2.0, 4.0),
         (5.2, 4.2, 1.7, 5.2)]
for k, (ang, largo, ancho, caida) in enumerate(HOJAS):
    hoja_cono(ang, largo, ancho, caida, 
              "#8BE04E" if k % 2 == 0 else "#6FD13A")
# - -- -- - - -  CUCURUCHO QUE SE FUNDE ARRIBA  - - - - - - 
for i in range(26):
    y = -9 + i * 0.4                             
    s = (y + 9) / 10                             # 0 abajo, 1 arriba 
    r = 0.8 + 3.2 * s ** 0.85                     
    n = int(2 * math.pi * r / 0.5) + 1
    for j in range(n):
        a = j * 2 * math.pi / n
        corte = 1.0 - 2.2 * abs(math.sin(2.5 * a))    # antes 0.8: picos mucho mas marcados 
        if y > corte:
            continue
        arriba = max(0.0, (s - 0.35 / 0.65))          # antes (s - 0.6) / 0.4: empieza a aclararse antes 
        if random.random() < arriba ** 1.2 * 0.95:    # antes 1.5 y 0.7: casi desaparece arriba 
            continue
        rr = r * (1 + 0.07 * math.cos(5 * a)) 
        if random.random() < arriba * 0.7:            # antes 0.5: más verde mezclado 
            color = "#66BB6A" 
        else:  
         color = "#E8E8E8" if j % 2 else "#BBBBBB"
        puntos.append((rr * math.cos(a), y, rr * math.sin(a), color))
#lazo rosa 
ROSA = "#E91E63"
zl = 1.4         # lo saca un poco hacia delante
yl = -8.0        # altura de los lazos
for lado in (-1, 1):
    for s in (0.4, 0.7, 1.0):
        pasos= int(s * 20)
        for m in range(pasos):
            a = m * 2 * math.pi / pasos
            puntos.append((lado * 1.5 + 1.1 * s * math.cos(a),
                           yl + 0.7 * s * math.sin(a),
                           zl, ROSA))
for dx in (-0.3, 0, 0.3):                  # nudo
    for dy in (-0.3, 0, 0.3):
        puntos.append((dx, yl + dy, zl + 0.1, ROSA))
for lado in (-1, 1):                       # colas
    for i in range(7):
        puntos.append((lado * (0.3 + i * 0.12), yl - 0.5 - i * 0.25,
                       zl, ROSA))
        puntos.append((lado * (0.5 + i * 0.12), yl - 0.5 - i * 0.25,
                       zl, ROSA))
# - - - - - -  CINTA ROSA ALREDEDOR DEL CONO - - - - - - -
r_cinta = 0.8 + 3.2 * ((yl + 9) / 10) ** 0.85 + 0.25        
for k in range(5):                                # 5 anillos = cinta con grosor
    y = yl -0.3 * k * 0.15     
    n = int(2 * math.pi * r_cinta / 0.3) + 1
    for j in range(n):
        a = j * 2 * math.pi / n
        puntos.append((r_cinta * math.cos(a), y, r_cinta * math.sin(a), ROSA))                 

# manojo de tallos que sale por abajo 
for k in range(5):
    for i in range(18):
        y = -9.5 - i * 0.15
        puntos.append(((k - 2) * 0.2, y, ((k * 3) % 5 -2 ) * 0.2, "#4CAF50"))
# - -  - -- -  - - BRILLITOS QUE GIRAN CON EL RAMO ---------- -
for _ in range(80):
    a = random.uniform(0, 2 * math.pi)
    r = random.uniform(8, 14)               # a qué distancia del ramo
    y = random.uniform(-6, 12)              # a qué altura
    color = random.choice(["#FFFFFE",  "#FFFFFD",  "#FFFFFC"])
    puntos.append((r * math.cos(a), y, r * math.sin(a), color))
LETRAS = {"#4CAF50": "|",     #tallos
          "#66BB6A": "#",     #hojas
          "#43A047": "#",
          "#E8E8E8": "=",
          "#BBBBBB": "-",
          "#CFE8C0": "=",
          "#A9D18E": "-",
          "#F2B8C8": "=",
          "#D98CA6": "-",
          "#FFFFFE": "*",
          "#FFFFFD": ".",
          "#FFFFFC": "+"}
# - - - - - - - RATÓN Y PREGUNTA- - - - - - - - 
PREGUNTA = "¿M'ESTIMES?"
COLOR_NOTA = "#C65D6B"
SI_POS = (325, 410)
estado = {"ang": 0.0, "incl": 0.15, "arrastrando": False, "x": 0, "y": 0,
          "fase": "pregunta", "inicio": 0.0, "si": 0.0, "no": [575, 410],
          "no_visible": True}
def cerca(e, pos, dx, dy):
    return abs(e.x - pos[0]) < dx and abs(e.y - pos[1]) < dy

def pulsar(e):
    if estado["fase"] == "pregunta":
        if estado ["si"] == 0.0 and cerca(e, SI_POS, 60, 25):
            estado["si"] = time.time()
        if cerca(e, estado["no"], 60, 25):
            estado["no_visible"] = False
        return
    estado["arrastrando"] = True
    estado["x"], estado["y"] = e.x, e.y

def arrastrar(e):
    if not estado["arrastrando"]:
        return 
    estado["ang"] += (e.x - estado["x"]) * 0.01
    estado["incl"] += (e.y - estado["y"]) * 0.005
    estado["incl"] = max(0, min(0.6, estado["incl"]))
    estado["x"], estado["y"] = e.x, e.y

def soltar(e):
    estado["arrastrando"] = False

def mover(e):                 # el "no" se escapa del ratón
    if estado["fase"] == "pregunta" and estado["si"]  == 0.0 and cerca(e, estado["no"], 70, 35):
        for _ in range(40):
            nx = random.randint(250, 650)
            ny = random.randint(385, 460)
            if math.hypot(nx - e.x, ny - e.y) > 110 and math.hypot(nx - SI_POS[0], ny - SI_POS[1]) > 90:
                estado["no"] = [nx, ny]
                break

lienzo.bind("<ButtonPress-1>", pulsar)
lienzo.bind("<B1-Motion>", arrastrar)
lienzo.bind("<ButtonRelease-1>", soltar)
lienzo.bind("<Motion>", mover)

def mezclar(c1,c2, k):     #mezcla dos colores: k=0 es c1, k=1 es c2, 
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#{:02x}{:02x}{:02x}".format(*[int(a[i] + (b[i] - a[i]) * k) for i in range(3)])

def pregunta():
    k = 0.0
    if estado["si"]:
        k = min(1.0, (time.time() - estado["si"]) / 1.0)           # 0 -> 1 en un segundo
    fondo = "#101323"
    papel = mezclar("#F3EEE6", fondo, k)
    borde = mezclar("#D5CEC4", fondo, k)
    texto = mezclar(COLOR_NOTA, fondo, k)
    lienzo.create_rectangle(170, 255, 730, 495, fill=papel, outline=borde, width=3)
    lienzo.create_rectangle(185, 270, 715, 480, outline=borde, width=1)
    lienzo.create_text(450, 335, text=PREGUNTA, fill=texto, font=("Courier New", 16))
    marca = "[x]" if estado["si"] else "[ ]"
    lienzo.create_text(SI_POS[0], SI_POS[1], text=marca + "sí", fill=texto, font=("Courier New", 14))
    if estado["no_visible"]:
        lienzo.create_text(estado["no"][0], estado["no"][1], text="[ ] no", fill=texto, font=("Courier New", 14))


DURACION = 5                 

def dibujar():
    lienzo.delete("all")
    if estado["fase"] == "pregunta":
        if estado["si"] and time.time() - estado["si"] > 1.0:
            estado["fase"] = "ramo"
            estado["inicio"] = time.time()
        else:
            pregunta()
            ventana.after(16, dibujar)
            return
    t = time.time() - estado["inicio"]
    nivel = min(12.5, -12.5 + t * 25 / DURACION)   
    letras_msg = max(0 , (t - DURACION) * 5 )      
    if not estado["arrastrando"]:
       estado["ang"] += 0.04        
    ang = estado["ang"]
    INCL = estado["incl"]
    lista = []
    for x, y, z, color in puntos:
        if y > nivel:     
            continue
        xr = x * math.cos(ang) + z * math.sin(ang)
        zr = -x * math.sin(ang) + z * math.cos(ang)
        yr = y * math.cos(INCL) - zr * math.sin(INCL)
        zz = y * math.sin(INCL) + zr * math.cos(INCL)
        lista.append((zz, xr, yr, color))
    lista.sort()
    for zr, xr, y, color in lista:
        sx = 450 + xr * 30
        sy = 400 - y * 24
        letra = LETRAS.get(color, "@")
        lienzo.create_text(sx, sy, text=letra, fill=color, font=("Consolas", 8, "bold"))
    MENSAJE = "para ti♥"
    lienzo.create_text(450, 735, text=MENSAJE[:int(letras_msg)], fill="#FF8FB1", font=("Arial", 18))
    ventana.after(16, dibujar)

dibujar()
ventana.mainloop()