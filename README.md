# IT Agente Mesa de Ayuda 🤖💬

Este repositorio contiene un agente conversacional (chatbot) diseñado para actuar como un asistente de soporte técnico de IT de primer nivel. El sistema interactúa con los usuarios para diagnosticar problemas comunes de hardware, software y conectividad, guiándolos hacia una solución mediante una estructura lógica y eficiente.

Desarrollado en **Python**, utiliza **Streamlit** para ofrecer una interfaz web moderna, intuitiva y fluida utilizando componentes nativos de chat (`st.chat_message` y `st.chat_input`).

## 🚀 Características Principales

- **Máquina de Estados Eficiente:** El flujo de la conversación está gestionado por un sistema de estados robusto, asegurando que el agente mantenga el contexto de la sesión y guíe al usuario paso a paso.
- **Búsqueda Difusa (Fuzzy Matching):** Implementación de la librería `difflib` para interpretar de manera flexible las respuestas y comandos del usuario, reduciendo errores por tipografía o variaciones en el texto.
- **Persistencia de Datos (Logs):** Almacenamiento local de interacciones y registros de soporte en formato estructurado **JSON**.
- **Interfaz Nativa y Reactiva:** Migración completa a los componentes de chat modernos de Streamlit para una experiencia de usuario fluida en tiempo real.

## 🛠️ Arquitectura y Tecnologías

El proyecto se enfoca en la robustez del código y la separación de responsabilidades:
- **Lenguaje:** Python 3.10+
- **Frontend/UI:** Streamlit (Componentes dinámicos de chat)
- **Procesamiento de Texto:** Búsqueda difusa basada en reglas (`difflib`)
- **Almacenamiento:** Archivos planos JSON para trazabilidad de tickets
