'''
***Agente Mesa de Ayuda Sistemas***
Materia: Desarrollo de Sistemas de Inteligencia Artificial
Integrantes Muiña Jose Ignacio, Arnejo Suarez Diego Arturo
'''

# ──────────────────────────────────────────────
# BASE DE CONOCIMIENTO
# ──────────────────────────────────────────────
PROBLEMAS = [
    
    {
        "id": "wifi_sector", 
        "prioridad": "P2 - ALTA",
        "descripcion": "Wi-Fi no funciona en un sector específico.",
        "claves": ["wifi area", "wifi sector", "sin wifi en el sector"],
        "pregunta_filtro": "¿Ya revisaste si el Access Point del techo tiene alguna luz roja encendida?",
        "solucion_alternativa": "Se derivó el caso al técnico de guardia para revisar el equipo físico del sector. Te contactarán a la brevedad."
    },
    {
        "id": "internet_masivo", 
        "prioridad": "P1 - CRÍTICA",
        "descripcion": "Corte de internet masivo en un piso o área entera.",
        "claves": ["sin internet piso","sin internet en el piso", "todos sin internet", "internet caido", "corte general"],
        "pregunta_filtro": "¿Ya verificaste que el corte afecta a todo tu sector y no solo a tu computadora?",
        "solucion_alternativa": "El equipo de infraestructura ya fue alertado para revisar los switches principales. Por favor esperá la notificación de resolución."
    },
    {
        "id": "vpn_masiva", 
        "prioridad": "P1 - CRÍTICA",
        "descripcion": "Falla masiva de la VPN corporativa.",
        "claves": ["nadie con vpn", "vpn todos", "vpn caida"],
        "pregunta_filtro": "¿Ya verificaste que a tus compañeros de equipo tampoco les conecta la VPN?",
        "solucion_alternativa": "El equipo de redes está trabajando en el servidor central de VPN. Evitá reinicios manuales y esperá la notificación."
    },
    {
        "id": "internet_individual", 
        "prioridad": "P3 - MEDIA",
        "descripcion": "Problema individual de conectividad.",
        "claves": ["no tengo internet", "mi internet no anda", "no me anda internet", "no funciona internet"],
        "pregunta_filtro": "¿Ya verificaste que el cable de red esté bien enchufado en la compu y en la pared?",
        "solucion_alternativa": "Ejecutá en CMD el comando `ipconfig /flushdns` para reiniciar tu conexión y volvé a intentarlo."
    },
    {
        "id": "carpeta_compartida", 
        "prioridad": "P3 - MEDIA",
        "descripcion": "No se puede acceder a carpetas compartidas.",
        "claves": ["carpeta compartida", "no entra al servidor"],
        "pregunta_filtro": "¿Ya verificaste que estás conectado a la red de la empresa o que tenés internet actualmente?",
        "solucion_alternativa": "En el explorador de archivos, escribí en la barra de arriba: `\\\\192.168.1.50` para forzar la entrada al servidor."
    },
    {
        "id": "vpn_individual", 
        "prioridad": "P3 - MEDIA",
        "descripcion": "VPN individual no funciona o da error.",
        "claves": ["vpn no funciona", "no funciona vpn", "error vpn", "mi vpn"],
        "pregunta_filtro": "¿Ya verificaste que tu usuario y contraseña de red no estén vencidos?",
        "solucion_alternativa": "Cerrá por completo el cliente VPN desde la barra de tareas, volvé a abrirlo e intentá conectar de nuevo."
    },
    {
        "id": "impresora_red", 
        "prioridad": "P3 - MEDIA",
        "descripcion": "La impresora en red no responde o está desconectada.",
        "claves": ["no puedo imprimir", "la impresora no responde", "impresora desconectada"],
        "pregunta_filtro": "¿Ya revisaste que la impresora tenga hojas, tóner y no tenga trabas de papel?",
        "solucion_alternativa": "Abrí CMD y escribí `ping 192.168.1.200` para verificar si la red llega hasta la impresora."
    },
    {
        "id": "red_lenta", 
        "prioridad": "P3 - MEDIA",
        "descripcion": "Internet funciona muy lento en el equipo.",
        "claves": ["internet lento", "navegacion lenta", "tarda en cargar"],
        "pregunta_filtro": "¿Ya cerraste pestañas de video (YouTube/Netflix) o descargas pesadas en segundo plano?",
        "solucion_alternativa": "En CMD ejecutá `ipconfig /flushdns` y luego borrá el historial y caché de tu navegador de internet."
    },
    {
        "id": "microcortes", 
        "prioridad": "P3 - MEDIA",
        "descripcion": "Desconexiones intermitentes o microcortes de red.",
        "claves": ["se corta internet", "microcortes", "desconexiones seguido"],
        "pregunta_filtro": "¿Ya verificaste que las fichas RJ45 del cable de red estén bien firmes y hagan 'click'?",
        "solucion_alternativa": "Probá conectando un cable de red diferente para descartar que el tuyo esté dañado internamente."
    },
    {
        "id": "contrasena_wifi", 
        "prioridad": "P4 - BAJA",
        "descripcion": "Consulta de contraseña del Wi-Fi corporativo o visitas.",
        "claves": ["contrasena wifi", "clave wifi", "password wifi"],
        "pregunta_filtro": "¿Ya verificaste si necesitás la red de visitas en lugar de la red corporativa?",
        "solucion_alternativa": "• **Red de Visitas:** Solicitá la contraseña en la Recepción del edificio.\n• **Red Corporativa:** Usá tu mismo usuario y contraseña de Windows para conectarte."
    }
    
]

# ──────────────────────────────────────────────
# MENÚ DE AYUDA SINCRO
# ──────────────────────────────────────────────
MENU_AYUDA = """
**Podés consultarme sobre:**

• 🌐 **Conectividad:** 'no tengo internet', 'no anda internet'
• 📶 **Redes WiFi:** 'wifi sector', 'contraseña wifi'
• 🏢 **Internet Masivo:** 'sin internet en el piso', 'corte general'
• 📁 **Servidores:** 'carpeta compartida', 'no entra al servidor'
• 🔒 **VPN:** 'error vpn', 'la vpn no funciona', 'vpn caida'
• 🖨️ **Impresoras:** 'no puedo imprimir'
• 🐌 **Rendimiento:** 'internet lento', 'se corta internet'
"""