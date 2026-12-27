# ⚡ Tu Primer Programa en HyperCode

> **De cero a ejecutar HyperCode en 5 minutos. Diseñado para un flujo amigable con TDAH.**

HyperCode está pensado para programadores neurodivergentes: escribe tu primer programa paso a paso, sin perderte en pantallas llenas de texto.

## 🎯 Lo que vas a hacer

1. Instalar HyperCode (1 minuto)
2. Ejecutar tu primer programa (30 segundos)
3. Probar un ejemplo interactivo (2 minutos)
4. Explorar los siguientes pasos (1 minuto)

**Tiempo total: ~5 minutos**

---

## Paso 1: Instalar HyperCode ⏱️ 1 min

### Opción A: Instalación con una sola línea (Recomendado)

**macOS/Linux:**
```bash
curl -sSL https://raw.githubusercontent.com/welshDog/hypercode/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
iwr https://raw.githubusercontent.com/welshDog/hypercode/main/install.ps1 | iex
```

### Opción B: Instalación manual

```bash
# Clonar el repositorio
git clone https://github.com/welshDog/hypercode.git
cd hypercode

# Instalar dependencias
pip install -r requirements.lock

# Verificar la instalación
python -m src.hypercode --version
```

**🟢 Punto de control TDAH:** ¿Instalación lista? ¡Genial! Respira. El siguiente paso es ejecutar código.

---

## Paso 2: Ejecutar tu primer programa ⏱️ 30 seg

Vamos a ejecutar el clásico ejemplo "Hola, Mundo":

```bash
python -m src.hypercode examples/demo_hello.hc
```

**Salida esperada:**
```
👋 Hello from HyperCode!
✨ Your first program is running!
```

### ¿Qué acaba de pasar?

¡Ejecutaste un archivo `.hc` (HyperCode)! El intérprete:
1. Leyó tu código
2. Analizó la sintaxis
3. Ejecutó las instrucciones
4. Mostró el resultado

**🟡 Consejo para dislexia:** Los archivos de código terminan en `.hc` → fácil de recordar: **H**yper**C**ode

---

## Paso 3: Probar un ejemplo interactivo ⏱️ 2 min

### Crea tu propio programa

**Crea un archivo llamado `my_first.hc`:**

```hypercode
# Esto es un comentario - ¡es solo para humanos!

define greet with name:
  show "Hello, " plus name plus "!"
  show "Welcome to HyperCode!"

greet with "BROski"
```

**Ejecútalo:**
```bash
python -m src.hypercode my_first.hc
```

**Salida esperada:**
```
Hello, BROski!
Welcome to HyperCode!
```

### ¡Modifícalo!

Cambia `"BROski"` por tu nombre y ejecútalo de nuevo. ¿Ves? ¡Estás programando!

**🟯 Consejo para autismo:** HyperCode sigue patrones predecibles. `define...with` siempre significa "crear una función".

---

## Paso 4: Explorar ejemplos ⏱️ 1 min

HyperCode viene con programas de ejemplo para aprender:

```bash
# Listar todos los ejemplos
ls examples/

# Probar la calculadora
python -m src.hypercode examples/demo_calculator.hc

# Probar un juego
python -m src.hypercode examples/demo_game.hc

# Ver funciones de IA
python -m src.hypercode examples/demo_ai_assist.hc
```

### Categorías de ejemplos

- **Básicos** - Variables, funciones, bucles
- **Juegos** - Programas interactivos sencillos
- **Herramientas** - Utilidades y automatizaciones
- **IA** - Ejemplos de programación asistida por IA

---

## 🎓 Siguientes pasos

### ¿Quieres aprender más?

**Camino para principiantes:**
1. [Tutorial del lenguaje](../guides/TUTORIAL.md) - Aprende la sintaxis paso a paso
2. [Buenas prácticas](../reference/BEST_PRACTICES.md) - Escribe HyperCode limpio
3. [Recetas](../RECIPES.md) - Soluciones para copiar y pegar

**Camino para constructores:**
1. [Resumen de arquitectura](../architecture/ARCHITECTURE.md) - Cómo funciona HyperCode
2. [Referencia de la API](../reference/API_REFERENCE.md) - Funciones integradas
3. [Guía de contribución](../community/CONTRIBUTING.md) - Añade funciones

**Camino para usuarios avanzados:**
1. [Guía de integración con IA](../guides/AI_INTEGRATION_GUIDE.md) - Potencia con IA
2. [Extensión de VS Code](../../vscode-extension/README.md) - Soporte en el editor
3. [Ejemplos avanzados](../../examples/advanced/) - Programas complejos

---

## 🛠️ Solución de problemas

### "Command not found: python"

**Prueba:** `python3 -m src.hypercode` en su lugar

**¿Sigue sin funcionar?** Instala Python 3.10+: [python.org/downloads](https://www.python.org/downloads/)

### "ModuleNotFoundError"

**Solución:** Vuelve a ejecutar la instalación
```bash
pip install -r requirements.lock
```

### "SyntaxError in my .hc file"

**Revisa:**
- ¿Estás usando la sintaxis de HyperCode (no Python/JS)?
- ¿Cerraste todas las comillas y corchetes?
- Consulta la [hoja de referencia de sintaxis](../reference/LANGUAGE_REFERENCE.md)

### ¿Sigues atascado?

- 🐛 [Reportar un error](https://github.com/welshDog/hypercode/issues/new?labels=bug)
- 🤔 [Pedir ayuda](https://github.com/welshDog/hypercode/discussions/new?category=q-a)
- 💬 [Unirse a Discord](https://discord.gg/hypercode) (¡próximamente!)

---

## 🎮 Reto: ¡Construye algo!

Ahora que has ejecutado HyperCode, intenta construir:

### Retos fáciles (5-10 min cada uno)
- [ ] Un programa de saludo que pregunte tu nombre
- [ ] Una calculadora simple (sumar, restar, multiplicar, dividir)
- [ ] Un juego de adivinar números

### Retos intermedios (15-30 min cada uno)
- [ ] Un gestor de lista de tareas
- [ ] Un generador de contraseñas
- [ ] Un lanzador de dados para juegos

### Retos difíciles (1+ hora)
- [ ] Un juego de aventuras basado en texto
- [ ] Un organizador de archivos
- [ ] Un chatbot usando IA

**¡Comparte tus creaciones!** Etiquétalas con `#HyperCode` en redes sociales.

---

## ✨ Consejos para programadores neurodivergentes

### Para TDAH:
- **Usa temporizadores** - Programa en bloques de 25 min (Pomodoro)
- **Empieza pequeño** - Una función a la vez
- **Progreso visual** - Usa instrucciones `show` para ver resultados
- **Victorias rápidas** - Ejecuta código a menudo para mantener la motivación

### Para dislexia:
- **Resaltado de sintaxis** - Instala la extensión de VS Code
- **Fuentes legibles** - Usa OpenDyslexic o Comic Sans
- **Autocompletado** - Deja que el editor te ayude
- **Lectura en voz alta** - Usa lectores de pantalla para la documentación

### Para autismo:
- **Estructura predecible** - HyperCode tiene patrones consistentes
- **Errores claros** - Los mensajes de error explican qué está mal
- **Documentación** - Todo está documentado
- **Rutina** - Sigue los tutoriales paso a paso

---

## 🚀 ¡Ya estás listo!

¡Felicidades, has completado la guía de inicio! Ahora puedes:

✅ Ejecutar programas de HyperCode
✅ Escribir sintaxis básica de HyperCode
✅ Explorar ejemplos
✅ Saber dónde encontrar ayuda

**¿Qué sigue?** Elige un camino de los [Siguientes pasos](#-siguientes-pasos) de arriba y ¡sigue construyendo!

---

**Hecho con 💜 por programadores neurodivergentes, para programadores neurodivergentes**

[Volver al README principal](../../README.md) | [Documentación completa](../README.md) | [Contribuir](../community/CONTRIBUTING.md)
