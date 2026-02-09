# 🤖 RPA – Automatización de Publicaciones en Facebook Groups

Sistema RPA desarrollado en **Python + Robocorp + Playwright** que automatiza la publicación de contenido (texto e imagen) 
en grupos de Facebook de forma controlada y semiautomática.

El bot permite iniciar sesión manualmente en Facebook y luego se encarga de:
- Buscar grupos según una palabra clave
- Ingresar a los grupos encontrados
- Crear publicaciones nuevas (NO comentarios)
- Escribir texto personalizado
- Adjuntar una imagen
- Publicar el contenido
- Guardar evidencias (screenshots)

---

## 🚀 Tecnologías utilizadas
- Python 3.10
- Robocorp
- Playwright (Browser Automation)
- RPA Framework
- Facebook Web UI
- VS Code

---

## ⚙️ Funcionamiento general
1. El bot abre Facebook
2. El usuario inicia sesión manualmente (por seguridad)
3. Se buscan grupos usando una palabra clave definida
4. Se ingresan a los grupos encontrados
5. Se crea una publicación nueva:
   - Se escribe el texto definido en `config.py`
   - Se adjunta una imagen desde la carpeta `images`
6. Se publica el contenido
7. Se guarda un screenshot como evidencia

---

## 📂 Estructura del proyecto
