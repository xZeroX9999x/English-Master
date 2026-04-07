# 🚀 GUÍA COMPLETA: Subir a GitHub e Instalar como Programa

## PARTE 1: PREPARAR TU PC

### Paso 1 — Instalar Git
1. Ve a **https://git-scm.com/downloads**
2. Descarga la versión para tu sistema (Windows/Mac/Linux)
3. Instálalo dejando todas las opciones por defecto
4. Verifica que funciona abriendo **CMD** y escribiendo:
```
git --version
```
Deberías ver algo como: `git version 2.xx.x`

### Paso 2 — Instalar Python (si no lo tienes)
1. Ve a **https://www.python.org/downloads/**
2. Descarga Python 3.7 o superior
3. **⚠️ MUY IMPORTANTE**: Al instalar, marca la casilla **"Add Python to PATH"**
4. Verifica en CMD:
```
python --version
```

---

## PARTE 2: CREAR CUENTA EN GITHUB

1. Ve a **https://github.com** y crea una cuenta gratuita
2. Confirma tu email
3. Guarda tu nombre de usuario (lo necesitarás)

---

## PARTE 3: CREAR EL REPOSITORIO EN GITHUB

### Opción A — Desde la web de GitHub (más fácil)

1. Inicia sesión en GitHub
2. Haz clic en el botón verde **"New"** (o ve a https://github.com/new)
3. Rellena:
   - **Repository name**: `english-master`
   - **Description**: `Aprende inglés desde cero hasta experto - Curso interactivo en terminal`
   - Marca **Public**
   - **NO** marques "Add a README file" (ya lo tenemos)
4. Haz clic en **"Create repository"**
5. GitHub te mostrará una URL como: `https://github.com/TU-USUARIO/english-master.git` — cópiala

### Opción B — Subir los archivos

Ahora abre **CMD** (en Windows: tecla Windows → escribe "cmd" → Enter):

```bash
# 1. Crea una carpeta para el proyecto y entra en ella
mkdir english-master
cd english-master

# 2. Copia TODOS estos archivos a esa carpeta:
#    - english_learner.py
#    - setup.py
#    - README.md
#    - LICENSE
#    - .gitignore

# 3. Inicializa Git
git init

# 4. Configura tu identidad (solo la primera vez)
git config --global user.name "Tu Nombre"
git config --global user.email "tu-email@ejemplo.com"

# 5. Agrega todos los archivos
git add .

# 6. Haz tu primer commit
git commit -m "Primer commit: English Master v1.0.0"

# 7. Conecta con tu repositorio de GitHub (usa TU URL)
git branch -M main
git remote add origin https://github.com/TU-USUARIO/english-master.git

# 8. Sube los archivos
git push -u origin main
```

**⚠️ La primera vez** te pedirá autenticarte. GitHub ya no acepta contraseñas directas,
así que necesitas un **Personal Access Token**:

1. Ve a: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Haz clic en "Generate new token (classic)"
3. Dale un nombre, selecciona el scope **"repo"** y genera
4. **Copia el token** (solo lo verás una vez)
5. Cuando CMD te pida la contraseña, **pega el token en lugar de tu contraseña**

---

## PARTE 4: CÓMO CUALQUIER PERSONA INSTALA Y USA EL PROGRAMA

### Método 1 — Instalación con pip (RECOMENDADO)

Cualquier persona con Python puede instalar tu programa con UN solo comando:

```bash
pip install git+https://github.com/TU-USUARIO/english-master.git
```

Y luego ejecutarlo simplemente escribiendo:

```bash
english-master
```

¡Listo! Se abre directamente como un programa en la terminal.

**Para desinstalar:**
```bash
pip uninstall english-master
```

### Método 2 — Clonar y ejecutar manualmente

```bash
# 1. Descargar el proyecto
git clone https://github.com/TU-USUARIO/english-master.git

# 2. Entrar a la carpeta
cd english-master

# 3. Ejecutar directamente
python english_learner.py
```

### Método 3 — Instalar localmente como programa

```bash
# 1. Descargar el proyecto
git clone https://github.com/TU-USUARIO/english-master.git

# 2. Entrar a la carpeta
cd english-master

# 3. Instalar como programa
pip install .

# 4. Ahora puedes ejecutarlo desde CUALQUIER carpeta:
english-master
```

---

## PARTE 5: ACTUALIZAR EL PROYECTO

Cuando hagas cambios al código y quieras subirlos:

```bash
# 1. Ve a la carpeta del proyecto
cd english-master

# 2. Verifica qué cambió
git status

# 3. Agrega los cambios
git add .

# 4. Haz un commit con mensaje descriptivo
git commit -m "Agregar nueva unidad sobre comida"

# 5. Sube los cambios
git push
```

---

## RESUMEN RÁPIDO

```
📁 Estructura de archivos que necesitas:
english-master/
├── english_learner.py    ← El programa principal
├── setup.py              ← Permite instalar con pip
├── README.md             ← Documentación del proyecto
├── LICENSE               ← Licencia MIT
└── .gitignore            ← Archivos que Git debe ignorar
```

```
🎮 Para el usuario final, solo necesita hacer:

  pip install git+https://github.com/TU-USUARIO/english-master.git
  english-master

¡Y ya puede usar el programa como un juego en su terminal!
```

---

## PREGUNTAS FRECUENTES

**¿Necesita internet para jugar?**
No. Una vez instalado, funciona 100% offline. Solo necesita internet para instalarlo.

**¿Dónde se guarda el progreso?**
En un archivo `english_master_progress.json` en la carpeta desde donde ejecutes el programa.

**¿Funciona en Windows, Mac y Linux?**
Sí, funciona en los tres sistemas operativos.

**¿Necesita mi IA o alguna conexión especial?**
No. Es un programa Python independiente que funciona solo, sin ninguna IA ni conexión.
