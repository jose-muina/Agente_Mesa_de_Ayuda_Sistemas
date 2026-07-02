'''
***Agente Mesa de Ayuda Sistemas***
Materia: Desarrollo de Sistemas de Inteligencia Artificial
Integrantes Muiña Jose Ignacio, Arnejo Suarez Diego Arturo
'''

import streamlit as st
import random
import json
import datetime
import os
import difflib
import re
from Problemas_MenuAyuda import PROBLEMAS, MENU_AYUDA

# Constante global para la base de datos de registros
RUTA_REGISTRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "registro_consultas.json")

# ──────────────────────────────────────────────
# CONFIGURACIÓN DE PÁGINA
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Mesa de Ayuda IT",
    page_icon="🖥️",
    layout="centered"
)

st.markdown("""
<style>
    .stApp { background-color: #0f1117; }

    .bot-bubble {
        background-color: #1e2130;
        border-left: 4px solid #4f8ef7;
        border-radius: 0 12px 12px 12px;
        padding: 12px 16px;
        margin: 6px 0 6px 0;
        color: #e0e6f0;
        font-size: 0.97rem;
        display: inline-block;
        max-width: 85%;
        word-wrap: break-word;
        overflow-wrap: break-word;
        white-space: normal;
    }
    .user-bubble {
        background-color: #1a3a5c;
        border-right: 4px solid #4f8ef7;
        border-radius: 12px 0 12px 12px;
        padding: 12px 16px;
        margin: 6px 0 6px auto;
        color: #e0e6f0;
        font-size: 0.97rem;
        display: inline-block;
        max-width: 85%;
        text-align: right;
        word-wrap: break-word;
        overflow-wrap: break-word;
        white-space: normal;
    }
    .timestamp {
        font-size: 0.72rem;
        color: #555e7a;
        margin: 0 4px 8px 4px;
    }
    .timestamp-right { text-align: right; }
    .bot-bubble li, .user-bubble li {
        margin-left: 16px;
        margin-bottom: 4px;
    }
    .bot-bubble br + br { display: none; }
    .bot-bubble code {
        background: #2d2d2d;
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 0.9rem;
    }
    h1 { color: #4f8ef7 !important; }
    footer { visibility: hidden; }

    .historial-item {
        background: #1e2130;
        border-radius: 8px;
        padding: 10px 12px;
        margin-bottom: 10px;
        font-size: 0.85rem;
        color: #c0c8e0;
        border-left: 3px solid #4f8ef7;
        word-wrap: break-word;
    }
    .historial-item strong { color: #ffffff; }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# CONJUNTOS DE INTENCIONES (Logica)
# ──────────────────────────────────────────────
RESPUESTAS_SI = {
    "si", "dale", "claro", "obvio", "por supuesto",
    "afirmativo", "correcto", "exacto",
    "confirmo", "efectivamente", "ok", "okey"
}
RESPUESTAS_NO = {
    "no", "negativo", "todavia no",
    "nada", "ninguno", "ninguna"
}
RESPUESTAS_INDEFINIDAS = {
    "no se", "no entiendo", "no entendi", "no comprendo", 
    "cual", "que significa", "no tengo idea", "mas o menos", 
    "depende"
}

# ──────────────────────────────────────────────
# 1. NORMALIZACIÓN (Logica)
# ──────────────────────────────────────────────
def limpiar_texto(texto):
    texto = texto.lower()
    
    for original, nuevo in [("á","a"),("é","e"),("í","i"),("ó","o"), ("ú","u"), ("ñ","n")]:
        texto = texto.replace(original, nuevo)
        
    for simbolo in ["+", "-", "?", "!", ",", ".", "_", "*", "/"]:
        texto = texto.replace(simbolo, "")
    
    sinonimos = {
        "net": "internet", 
        "wi-fi": "wifi", 
        "inalambrico": "wifi",
        "red": "internet", 
        "conexion": "internet", 
        "conectividad": "internet",
        "navegar": "internet", 
        "navegacion": "internet",
        "remoto": "vpn", 
        "server": "servidor",
        "carpeta": "carpeta compartida", 
        "unidad": "carpeta compartida",
        "cortando": "microcortes", 
        "cae": "microcortes"
    }
    
    texto = re.sub(r'\bse va\b', 'microcortes', texto)
    
    palabras = texto.split()
    texto = " ".join([sinonimos.get(p, p) for p in palabras])
    
    return texto.strip()

# ──────────────────────────────────────────────
# DETECTOR DE INTENCIÓN (Logica)
# ──────────────────────────────────────────────
def detectar_intencion(texto_norm):
    if texto_norm in RESPUESTAS_SI:
        return "si"
    if texto_norm in RESPUESTAS_NO:
        return "no"
    if texto_norm in RESPUESTAS_INDEFINIDAS:
        return "indefinido"
        
    for palabra in RESPUESTAS_INDEFINIDAS:
        if palabra in texto_norm:
            return "indefinido"
    for palabra in RESPUESTAS_SI:
        if palabra in texto_norm.split():
            return "si"
    for palabra in RESPUESTAS_NO:
        if palabra in texto_norm.split():
            return "no"
    return "indefinido"

# ──────────────────────────────────────────────
# 2. GUARDAR / CARGAR REGISTRO JSON (Logica)
# ──────────────────────────────────────────────
def guardar_registro(consulta_usuario, problema_detectado, estado, ticket=None):
    fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    nuevo_registro = {
        "fecha_hora": fecha_hora,
        "usuario": st.session_state.get("nombre_usuario", "desconocido"),
        "usuario_input": consulta_usuario,
        "categoria": problema_detectado["descripcion"] if problema_detectado else "No identificado",
        "gravedad": problema_detectado["prioridad"] if problema_detectado else "N/A",
        "estado_resolucion": estado,
        "ticket_generado": ticket
    }
    lista_registros = []
    if os.path.exists(RUTA_REGISTRO): 
        with open(RUTA_REGISTRO, "r", encoding="utf-8") as f: 
            try:
                lista_registros = json.load(f)
            except json.JSONDecodeError:
                lista_registros = []
    lista_registros.append(nuevo_registro)
    with open(RUTA_REGISTRO, "w", encoding="utf-8") as f: 
        json.dump(lista_registros, f, indent=4, ensure_ascii=False)

def cargar_registros():
    if os.path.exists(RUTA_REGISTRO): 
        with open(RUTA_REGISTRO, "r", encoding="utf-8") as f: 
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

# ──────────────────────────────────────────────
# 3. MOTOR DE BÚSQUEDA (Logica)
# ──────────────────────────────────────────────
def buscar_problema(mensaje_usuario):
    mensaje_norm = limpiar_texto(mensaje_usuario)
    for problema in PROBLEMAS:
        for clave in problema["claves"]:
            if clave in mensaje_norm:
                return problema, None
                
    palabras_claves_unicas = set()
    mapeo_palabra_a_clave = {}
    for problema in PROBLEMAS:
        for clave in problema["claves"]:
            for palabra in clave.split():
                if len(palabra) > 2:
                    palabras_claves_unicas.add(palabra)
                    mapeo_palabra_a_clave[palabra] = clave
                    
    for pal_usr in mensaje_norm.split():
        coincidencias = difflib.get_close_matches(pal_usr, list(palabras_claves_unicas), n=1, cutoff=0.6)
        if coincidencias:
            return None, mapeo_palabra_a_clave[coincidencias[0]]
    return None, None

# ──────────────────────────────────────────────
# 4. HELPERS DE INTERFAZ
# ──────────────────────────────────────────────
def md_a_html(texto):
    texto = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', texto)
    texto = re.sub(r'\*(.*?)\*', r'<em>\1</em>', texto)
    texto = re.sub(r'`(.*?)`', r'<code>\1</code>', texto)
    
    lineas = texto.split('\n')
    html_lineas = []
    dentro_de_lista = False
    
    for linea in lineas:
        stripped = linea.strip()
        if stripped.startswith('•') or stripped.startswith('-') or stripped.startswith('*'):
            if not dentro_de_lista:
                html_lineas.append('<ul style="margin: 0; padding-left: 20px; list-style-type: disc;">')
                dentro_de_lista = True
            contenido_item = stripped[1:].strip()
            html_lineas.append(f'<li style="margin: 4px 0;">{contenido_item}</li>')
        else:
            if dentro_de_lista:
                html_lineas.append('</ul>')
                dentro_de_lista = False
                
            if stripped == '':
                html_lineas.append('<div style="height: 8px;"></div>')
            else:
                html_lineas.append(f'<div style="margin-bottom: 6px;">{linea}</div>')
                
    if dentro_de_lista:
        html_lineas.append('</ul>')
        
    return ''.join(html_lineas)

def render_chat():
    for msg in st.session_state.historia:
        texto_html = md_a_html(msg["texto"])
        hora = msg.get("hora", "")
        if msg["rol"] == "bot" or msg["rol"] == "assistant":
            st.markdown(f'<div class="bot-bubble">🤖 {texto_html}</div>', unsafe_allow_html=True)
            if hora:
                st.markdown(f'<div class="timestamp">{hora}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="user-bubble">{texto_html}</div>', unsafe_allow_html=True)
            if hora:
                st.markdown(f'<div class="timestamp timestamp-right">{hora}</div>', unsafe_allow_html=True)

def ahora():
    return datetime.datetime.now().strftime("%H:%M")

def agregar_bot(texto):
    st.session_state.historia.append({"rol": "bot", "texto": texto, "hora": ahora()})

# ──────────────────────────────────────────────
# 5. INICIALIZACIÓN DEL ESTADO
# ──────────────────────────────────────────────
def init_state():
    defaults = {
        "historia": [],
        "etapa": "pidiendo_usuario",
        "problema_actual": None,
        "consulta_original": "",
        "nombre_usuario": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

if not st.session_state.historia:
    agregar_bot("¡Hola! 👋 Soy el asistente de soporte IT.\n\nAntes de empezar, ingresá tu número de usuario *(ej: u92324)*:")

# ──────────────────────────────────────────────
# 6. SIDEBAR — HISTORIAL Y EXPORTAR
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📋 Historial de consultas")
    registros = cargar_registros()

    if registros:
        json_str = json.dumps(registros, indent=4, ensure_ascii=False)
        st.download_button(
            label="⬇️ Exportar historial JSON",
            data=json_str.encode("utf-8"),
            file_name=f"historial_{datetime.date.today()}.json",
            mime="application/json",
            use_container_width=True
        )
        st.divider()
        for reg in reversed(registros[-10:]):
            estado_icon = {
                "Solucionado por Bot": "✅",
                "Derivado a técnico": "🎫",
                "Derivado automáticamente por criticidad": "🚨",
                "Paso básico no realizado - derivado a técnico": "🎫",
                "Paso básico no realizado": "⚠️",
                "Incidente Masivo Asociado": "📢"
            }
            icon = estado_icon.get(reg["estado_resolucion"], "📌")
            ticket_txt = f"<br><strong>Ticket:</strong> #{reg['ticket_generado']}" if reg.get('ticket_generado') else ""
            usuario_txt = reg.get('usuario', 'desconocido')
            st.markdown(f"""
            <div class="historial-item">
                <strong>{reg['fecha_hora']}</strong><br>
                👤 {usuario_txt}<br>
                📝 {reg['usuario_input']}<br>
                𗂞 {reg['categoria']}<br>
                {icon} {reg['estado_resolucion']}
                {ticket_txt}
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Aún no hay consultas registradas.")

# ──────────────────────────────────────────────
# 7. INTERFAZ PRINCIPAL
# ──────────────────────────────────────────────
st.title("🖥️ Mesa de Ayuda IT")
st.caption("Soporte técnico automatizado · Escribí tu consulta abajo")

render_chat()

# ──────────────────────────────────────────────
# 8. INPUT Y LÓGICA DE FLUJO
# ──────────────────────────────────────────────
placeholders = {
    "pidiendo_usuario": "Ej: u92324, u12345...",
    "inicial": "Ej: no me conecta el internet, error vpn...",
    "esperando_filtro": "Respondé con sí o no...",
    "esperando_resolucion": "Respondé con sí o no...",
    "esperando_ticket_por_paso": "Respondé con sí o no...",
}
placeholder_actual = placeholders.get(st.session_state.etapa, "Escribí tu consulta...")

user_input = st.chat_input(placeholder_actual)

if user_input:
    texto = user_input.strip()
    texto_norm = limpiar_texto(texto)
    
    st.session_state.historia.append({"rol": "user", "texto": texto, "hora": ahora()})
    etapa = st.session_state.etapa

    # ── SALVAVIDAS GLOBAL ────────────────────────────────────────
    if texto_norm == "ayuda" and etapa != "pidiendo_usuario":
        agregar_bot(MENU_AYUDA)
        st.session_state.etapa = "inicial"
        st.session_state.problema_actual = None
        st.rerun()

    # ── ETAPA: PIDIENDO USUARIO ──────────────────────────────────
    if etapa == "pidiendo_usuario":
        if re.match(r'^u\d{5,}$', texto.lower()):
            st.session_state.nombre_usuario = texto.upper()
            respuesta = (
                f"¡Gracias, **{texto.upper()}**! 👋 ¿En qué puedo ayudarte hoy?\n\n"
                f"Contame tu problema o escribí **ayuda** para ver las consultas disponibles."
            )
            agregar_bot(respuesta)
            st.session_state.etapa = "inicial"
        else:
            respuesta = (
                f"⚠️ Usuario incorrecto: **'{texto}'**\n\n"
                f"El formato correcto es una **u** seguida de al menos 5 números.\n"
                f"*Ejemplo: u92324, u12345*\n\n"
                f"Ingresá tu usuario nuevamente:"
            )
            agregar_bot(respuesta)
    
    # ── ETAPA INICIAL ────────────────────────────────────────────
    elif etapa == "inicial":
        st.session_state.consulta_original = texto

        resultado, sugerencia = buscar_problema(texto)
        if resultado:
            st.session_state.problema_actual = resultado
            respuesta = (
                f"Detecté el siguiente problema: **{resultado['descripcion']}**\n\n"
                f"👉 {resultado['pregunta_filtro']} *(respondé con sí o no)*"
            )
            agregar_bot(respuesta)
            st.session_state.etapa = "esperando_filtro"
        elif sugerencia:
            respuesta = (
                f"No entendí bien tu consulta. ¿Quizás quisiste decir algo relacionado con **'{sugerencia}'**?\n\n"
                f"Intentá reformularlo o consultá las opciones disponibles:\n\n{MENU_AYUDA}"
            )
            agregar_bot(respuesta)
            guardar_registro(texto, None, f"No identificado (Sugerido: {sugerencia})")
        else:
            respuesta = (
                f"No pude identificar tu problema con esa descripción.\n\n"
                f"Intentá usar palabras más específicas o consultá las opciones disponibles:\n\n{MENU_AYUDA}"
            )
            agregar_bot(respuesta)
            guardar_registro(texto, None, "No identificado")

    # ── ETAPA: ESPERANDO RESPUESTA AL FILTRO ─────────────────────────────────
    elif etapa == "esperando_filtro":
        problema = st.session_state.problema_actual
        intencion = detectar_intencion(texto_norm)

        if intencion == "indefinido":
            respuesta = (
                f"No entendí tu respuesta. 🤔\n\n"
                f"La pregunta era: *{problema['pregunta_filtro']}*\n\n"
                f"Por favor respondé con **sí** o **no** para poder ayudarte."
            )
            agregar_bot(respuesta)

        elif intencion == "si":
            respuesta = f"Entendido. Probemos esto:\n\n{problema['solucion_alternativa']}"
            agregar_bot(respuesta)
            
            # CASO P1: Caída masiva. NO genera ticket para evitar duplicaciones innecesarias.
            if "P1" in problema["prioridad"]:
                aviso = "📢 Al tratarse de un incidente masivo, el área técnica ya se encuentra centralizando la solución. No es necesario que abras un ticket individual."
                agregar_bot(aviso)
                guardar_registro(st.session_state.consulta_original, problema, "Incidente Masivo Asociado")
                st.session_state.etapa = "inicial"
                st.session_state.problema_actual = None
                
            # CASO P2: Incidente de sector físico. Requiere técnico in situ.
            elif "P2" in problema["prioridad"]:
                aviso = "🎫 Se abrió un ticket automáticamente por la urgencia del caso de sector. Un técnico se comunicará con vos a la brevedad."
                agregar_bot(aviso)
                guardar_registro(st.session_state.consulta_original, problema, "Derivado automáticamente por criticidad")
                st.session_state.etapa = "inicial"
                st.session_state.problema_actual = None
                
            # CASOS P3 y P4: Incidentes individuales estándares.
            else:
                pregunta_res = "¿Esto resolvió tu problema? *(respondé con sí o no)*"
                agregar_bot(pregunta_res)
                st.session_state.etapa = "esperando_resolucion"

        else:
            # Si el usuario responde "no" al filtro de un caso P1 o P2, es un caso aislado.
            if "P1" in problema["prioridad"] or "P2" in problema["prioridad"]:
                respuesta = (
                    "Entendido. Al no afectar a todo el sector, parece ser un caso aislado.\n\n"
                    f"¿Querés que abramos un ticket individual para que un técnico te contacte? *(respondé con **sí** o **no**)*"
                )
            else:
                respuesta = (
                    "Entendido. Te recomiendo realizar ese paso primero ya que suele resolver el problema.\n\n"
                    f"¿Querés que igualmente abramos un ticket para que un técnico te contacte? *(respondé con **sí** o **no**)*"
                )
            agregar_bot(respuesta)
            st.session_state.etapa = "esperando_ticket_por_paso"

    # ── ETAPA: CONFIRMAR TICKET TRAS PASO NO REALIZADO ───────────────────────
    elif etapa == "esperando_ticket_por_paso":
        problema = st.session_state.problema_actual
        intencion = detectar_intencion(texto_norm)

        if intencion == "indefinido":
            respuesta = "No entendí tu respuesta. Por favor respondé con **sí** para abrir un ticket o **no** para cerrar la consulta."
            agregar_bot(respuesta)

        elif intencion == "si":
            nro_ticket = random.randint(1000, 9999)
            respuesta = f"🎫 Se generó el **Ticket N°{nro_ticket}**. Un técnico te contactará a la brevedad."
            agregar_bot(respuesta)
            guardar_registro(st.session_state.consulta_original, problema, "Paso básico no realizado - derivado a técnico", ticket=nro_ticket)
            st.session_state.etapa = "inicial"
            st.session_state.problema_actual = None

        else:
            respuesta = "De acuerdo. Si después de realizar el paso el problema persiste, no dudes en volver a consultarme. 👋"
            agregar_bot(respuesta)
            guardar_registro(st.session_state.consulta_original, problema, "Paso básico no realizado")
            st.session_state.etapa = "inicial"
            st.session_state.problema_actual = None

    # ── ETAPA: ESPERANDO CONFIRMACIÓN DE RESOLUCIÓN ──────────────────────────
    elif etapa == "esperando_resolucion":
        problema = st.session_state.problema_actual
        intencion = detectar_intencion(texto_norm)

        if intencion == "indefinido":
            respuesta = "No entendí tu respuesta. ¿El problema quedó resuelto? Respondé con **sí** o **no**."
            agregar_bot(respuesta)

        elif intencion == "no":
            nro_ticket = random.randint(1000, 9999)
            respuesta = f"No pudimos resolverlo de forma automática.\n\n🎫 Se generó el **Ticket N°{nro_ticket}**. Un técnico te contactará a la brevedad."
            agregar_bot(respuesta)
            guardar_registro(st.session_state.consulta_original, problema, "Derivado a técnico", ticket=nro_ticket)
            st.session_state.etapa = "inicial"
            st.session_state.problema_actual = None

        else:
            respuesta = "¡Buenísimo! Me alegra haberte ayudado. 😊\n\n¿Hay algo más en lo que pueda ayudarte?"
            agregar_bot(respuesta)
            guardar_registro(st.session_state.consulta_original, problema, "Solucionado por Bot")
            st.session_state.etapa = "inicial"
            st.session_state.problema_actual = None

    st.rerun()