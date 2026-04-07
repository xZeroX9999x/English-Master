# 🇬🇧 English Master - De Cero a Experto

Un programa interactivo en Python para aprender inglés desde nivel principiante (A1) hasta experto (C2), diseñado para hispanohablantes.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Version](https://img.shields.io/badge/Version-1.0.0-orange.svg)

## ✨ Características

- **6 niveles CEFR**: A1 (Principiante) → A2 (Elemental) → B1 (Intermedio) → B2 (Intermedio Alto) → C1 (Avanzado) → C2 (Experto)
- **Guardado automático**: Tu progreso se guarda después de cada ejercicio
- **Cargar/Reiniciar**: Al iniciar, elige continuar donde lo dejaste o empezar desde cero
- **Lecciones completas**: Teoría, vocabulario con pronunciación y ejercicios interactivos
- **Múltiples tipos de ejercicios**: Traducción, opción múltiple, completar, ordenar palabras
- **Sistema de logros**: Desbloquea logros a medida que avanzas
- **Racha de estudio**: Mantén tu racha diaria para motivarte
- **Estadísticas detalladas**: Revisa tu rendimiento por unidad y nivel
- **Interfaz colorida**: Terminal con colores para una experiencia más agradable

## 📦 Instalación

### Requisitos
- Python 3.7 o superior
- No requiere dependencias externas (solo librería estándar de Python)

### Pasos

```bash
# 1. Clona el repositorio
git clone https://github.com/tu-usuario/english-master.git

# 2. Entra al directorio
cd english-master

# 3. Ejecuta el programa
python english_learner.py
```

## 🎮 Cómo Usar

### Primer inicio
Al ejecutar por primera vez, el programa creará automáticamente un nuevo perfil de progreso:

```
╔══════════════════════════════════════════════════════════════╗
║   🇬🇧  ENGLISH MASTER - De Cero a Experto  🇬🇧               ║
╚══════════════════════════════════════════════════════════════╝

  🆕 ¡Bienvenido! Empecemos desde cero.
```

### Inicios posteriores
El programa detectará tu progreso guardado y te dará opciones:

```
  📁 Se encontró progreso guardado.
  
  [1] 📂 Cargar progreso guardado
  [2] 🆕 Empezar desde cero
  [3] 🚪 Salir
```

### Menú principal
```
  [1] 📖 Continuar con la siguiente lección
  [2] 📚 Ver vocabulario aprendido
  [3] 🏆 Ver logros
  [4] 🗺️  Seleccionar nivel/unidad
  [5] 📊 Estadísticas detalladas
  [6] 🔄 Repetir un ejercicio
  [0] 🚪 Salir
```

### Flujo de aprendizaje
Cada unidad sigue este orden:
1. **📖 Lección teórica** - Lee la explicación del tema
2. **📚 Vocabulario** - Estudia las palabras nuevas con pronunciación
3. **✏️ Ejercicios** - Pon a prueba lo aprendido
4. **📊 Resultados** - Necesitas 70% para avanzar

## 📚 Contenido del Curso

| Nivel | Nombre | Unidades | Temas |
|-------|--------|----------|-------|
| A1 | Principiante | 5 | Abecedario, presentaciones, números, pronombres, verbo "to be" |
| A2 | Elemental | 3 | Presente simple, presente continuo, familia y descripciones |
| B1 | Intermedio | 3 | Pasado simple, futuro (will/going to), verbos modales |
| B2 | Intermedio Alto | 2 | Condicionales, phrasal verbs |
| C1 | Avanzado | 1 | Expresiones idiomáticas |
| C2 | Experto | 1 | Registro formal vs informal |

## 💾 Archivo de Progreso

El progreso se guarda en `english_master_progress.json` en el mismo directorio. Este archivo contiene:

- Nivel y unidad actual
- Puntuaciones por unidad
- Vocabulario aprendido
- Logros desbloqueados
- Racha de días
- Estadísticas generales

**⚠️ No edites este archivo manualmente** para evitar corrupción de datos.

## 🏆 Sistema de Logros

| Logro | Requisito |
|-------|-----------|
| 🎓 Primera Lección | Completa tu primer ejercicio |
| ⭐ 10 Respuestas Correctas | Acumula 10 respuestas correctas |
| 🌟 50 Respuestas Correctas | Acumula 50 respuestas correctas |
| 💫 100 Respuestas Correctas | Acumula 100 respuestas correctas |
| 🔥 Racha de 3 días | Estudia 3 días seguidos |
| 🔥🔥 Racha de 7 días | Estudia 7 días seguidos |
| 🔥🔥🔥 Racha de 30 días | Estudia 30 días seguidos |
| 🏅 Nivel A1-A2 | Completa todos los niveles básicos |
| 🥈 Nivel B1-B2 | Completa los niveles intermedios |
| 🥇 Nivel C1 | Completa el nivel avanzado |

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Puedes:

1. **Añadir más unidades** a los niveles existentes
2. **Agregar nuevos ejercicios** a las unidades
3. **Mejorar la pronunciación** guía
4. **Corregir errores** en el contenido
5. **Traducir** a otros idiomas base

### Cómo contribuir:
```bash
# 1. Haz fork del repositorio
# 2. Crea una rama
git checkout -b feature/nueva-unidad

# 3. Haz tus cambios y commit
git commit -m "Añadir nueva unidad sobre comida"

# 4. Push y crea un Pull Request
git push origin feature/nueva-unidad
```

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.

## 💡 Tips para el Aprendizaje

- **Constancia**: Estudia al menos 15-30 minutos diarios
- **Repetición**: Repite las unidades que te cuesten más
- **Práctica activa**: Intenta pensar en inglés durante el día
- **Inmersión**: Escucha música, podcasts y ve series en inglés
- **No tengas miedo**: Los errores son parte del aprendizaje

---

**¡Buena suerte en tu camino para dominar el inglés! 🚀🇬🇧**
