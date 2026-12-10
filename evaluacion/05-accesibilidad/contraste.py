def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
def blend(fg,bg,a):
    f=[int(fg[i:i+2],16) for i in (1,3,5)]; g=[int(bg[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join('%02x'%round(a*x+(1-a)*y) for x,y in zip(f,g))
pairs=[
("Texto principal","#1c1c1c","#f4f4f1","texto"),
("Texto gris secundario (14-15 px)","#5c5c5c","#f4f4f1","texto"),
("Texto gris sobre tarjeta blanca","#5c5c5c","#ffffff","texto"),
("Título blanco sobre encabezado verde","#ffffff","#1f6f43","texto"),
("Botón primario (blanco sobre verde)","#ffffff","#1f6f43","texto"),
("Botón secundario (verde sobre blanco)","#1f6f43","#ffffff","texto"),
("Enlace azul (btn-texto) sobre fondo","#1c4f8c","#f4f4f1","texto"),
("Chip rojo","#b3261e","#fbe4e2","texto"),
("Chip amarillo 'Técnico en camino'","#8a5a00","#fff1cc","texto"),
("Chip verde 'Reparado'","#1f6f43","#e3f1e8","texto"),
("Chip azul '1 en curso'","#1c4f8c","#e2ecf8","texto"),
("Mensaje de error","#b3261e","#fbe4e2","texto"),
("Aviso azul (texto)","#1c1c1c","#e2ecf8","texto"),
("Borde de tarjetas/opciones no elegidas","#c9c9c9","#ffffff","no-texto"),
("Borde de opciones vs fondo de pantalla","#c9c9c9","#f4f4f1","no-texto"),
("Barra de pasos pendiente","#c9c9c9","#f4f4f1","no-texto"),
("Barra de pasos hecha","#1f6f43","#f4f4f1","no-texto"),
("Franja gravedad amarilla","#d99a00","#ffffff","no-texto"),
("Franja gravedad gris","#888888","#ffffff","no-texto"),
("Franja gravedad roja","#b3261e","#ffffff","no-texto"),
("Borde 'Volver' (blanco 60%) sobre verde",blend("#ffffff","#1f6f43",0.6),"#1f6f43","no-texto"),
("Borde opción elegida (verde) vs blanco","#1f6f43","#ffffff","no-texto"),
("Borde punteado foto/audio","#5c5c5c","#ffffff","no-texto"),
]
for n,f,b,t in pairs:
    r=cr(f,b); req=4.5 if t=="texto" else 3.0
    print(f"{n}|{f}|{b}|{r:.2f}|{req}|{'Cumple' if r>=req else 'No cumple'}")
