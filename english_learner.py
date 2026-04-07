#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════╗
║          🇬🇧  ENGLISH MASTER - De Cero a Experto  🇬🇧         ║
║                                                              ║
║  Un programa interactivo para aprender inglés paso a paso    ║
║  desde nivel principiante (A1) hasta experto (C2).           ║
║                                                              ║
║  Características:                                            ║
║  • 6 niveles CEFR: A1, A2, B1, B2, C1, C2                  ║
║  • Vocabulario, gramática, ejercicios y quizzes              ║
║  • Guardado automático de progreso                           ║
║  • Interfaz en español para hispanohablantes                 ║
╚══════════════════════════════════════════════════════════════╝

Autor: English Master Project
Licencia: MIT
"""

import json
import os
import sys
import random
import time
from datetime import datetime
from pathlib import Path

# ─────────────────────────────────────────────────────────
# CONFIGURACIÓN
# ─────────────────────────────────────────────────────────
SAVE_FILE = "english_master_progress.json"
VERSION = "1.0.0"
MIN_SCORE_TO_ADVANCE = 70  # Porcentaje mínimo para avanzar de unidad

# ─────────────────────────────────────────────────────────
# COLORES PARA LA TERMINAL
# ─────────────────────────────────────────────────────────
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def colored(text, color):
    return f"{color}{text}{Colors.END}"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input(colored("\n⏎ Presiona Enter para continuar...", Colors.DIM))

# ─────────────────────────────────────────────────────────
# CONTENIDO DEL CURSO
# ─────────────────────────────────────────────────────────

COURSE_DATA = {
    "A1": {
        "name": "Principiante",
        "description": "Aprende las bases del inglés: saludos, presentaciones, números y frases esenciales.",
        "units": [
            {
                "title": "El Abecedario y Pronunciación",
                "lesson": """
📖 LECCIÓN: El Abecedario en Inglés (The Alphabet)

El abecedario inglés tiene 26 letras. Aquí tienes cada una con su pronunciación aproximada en español:

  A (ei)    B (bi)    C (si)    D (di)    E (i)
  F (ef)    G (yi)    H (eich)  I (ai)    J (yei)
  K (kei)   L (el)    M (em)    N (en)    O (ou)
  P (pi)    Q (kiu)   R (ar)    S (es)    T (ti)
  U (iu)    V (vi)    W (dabliu) X (eks)  Y (uai)
  Z (zi/zed)

🔑 PUNTOS CLAVE:
• Las vocales son: A, E, I, O, U
• La "H" en inglés es casi muda en muchas palabras
• La "R" suena diferente al español (más suave)
• "TH" es un sonido único: coloca la lengua entre los dientes

💡 CONSEJO: Practica deletreando tu nombre en inglés.
   Ejemplo: JUAN = Jay - Yu - Ei - En
""",
                "vocabulary": [
                    ("Hello", "Hola", "jelóu"),
                    ("Goodbye", "Adiós", "gudbái"),
                    ("Please", "Por favor", "plís"),
                    ("Thank you", "Gracias", "zénk iu"),
                    ("Yes", "Sí", "ies"),
                    ("No", "No", "nou"),
                    ("Sorry", "Lo siento / Perdón", "sori"),
                    ("Excuse me", "Disculpe", "ekskiús mi"),
                    ("Good morning", "Buenos días", "gud mórning"),
                    ("Good night", "Buenas noches", "gud náit"),
                ],
                "exercises": [
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'Hola' en inglés?",
                        "answer": "hello",
                        "hint": "Empieza con H..."
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'Gracias' en inglés?",
                        "answer": "thank you",
                        "hint": "Son dos palabras: Thank ___"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'Por favor' en inglés?",
                        "answer": "please",
                        "hint": "Suena como 'plís'"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'Buenos días' en inglés?",
                        "answer": "good morning",
                        "hint": "Good _______ (mañana)"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Qué significa 'Goodbye'?",
                        "options": ["Hola", "Adiós", "Gracias", "Por favor"],
                        "answer": 1,
                        "hint": "Es lo opuesto a 'Hello'"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuántas letras tiene el abecedario inglés?",
                        "options": ["24", "25", "26", "27"],
                        "answer": 2,
                        "hint": "Es una más que el español (sin la ñ)"
                    },
                    {
                        "type": "fill",
                        "question": "Completa: Good _____ight (Buenas noches)",
                        "answer": "n",
                        "hint": "La letra que falta suena como 'en'"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'Lo siento' en inglés?",
                        "answer": "sorry",
                        "hint": "Suena como 'sori'"
                    },
                ]
            },
            {
                "title": "Presentaciones Personales",
                "lesson": """
📖 LECCIÓN: Presentarte en Inglés (Introducing Yourself)

Frases esenciales para presentarte:

  • "My name is ___"      → Mi nombre es ___
  • "I am ___" / "I'm ___" → Yo soy ___
  • "Nice to meet you"     → Mucho gusto / Encantado
  • "How are you?"         → ¿Cómo estás?
  • "I'm fine, thank you"  → Estoy bien, gracias
  • "Where are you from?"  → ¿De dónde eres?
  • "I am from ___"        → Yo soy de ___

🗣️ DIÁLOGO DE EJEMPLO:
  A: Hello! My name is Carlos. What is your name?
  B: Hi! I'm Sarah. Nice to meet you!
  A: Nice to meet you too! Where are you from?
  B: I'm from the United States. And you?
  A: I'm from Mexico.

🔑 GRAMÁTICA BÁSICA:
  • "I am" se puede acortar a "I'm"
  • "What is" se puede acortar a "What's"
  • En inglés siempre se usa el pronombre (I, you, he, she...)
    No se puede omitir como en español.

💡 CONSEJO: Practica presentándote frente a un espejo.
""",
                "vocabulary": [
                    ("My name is...", "Mi nombre es...", "mai néim is"),
                    ("What is your name?", "¿Cuál es tu nombre?", "wot is ior néim"),
                    ("Nice to meet you", "Mucho gusto", "náis tu mit iu"),
                    ("How are you?", "¿Cómo estás?", "jáu ar iu"),
                    ("I'm fine", "Estoy bien", "aim fáin"),
                    ("Where are you from?", "¿De dónde eres?", "wer ar iu from"),
                    ("I am from...", "Soy de...", "ai am from"),
                    ("How old are you?", "¿Cuántos años tienes?", "jáu old ar iu"),
                    ("I am ... years old", "Tengo ... años", "ai am ... íirs old"),
                    ("What do you do?", "¿A qué te dedicas?", "wot du iu du"),
                ],
                "exercises": [
                    {
                        "type": "translate",
                        "question": "¿Cómo dices 'Mi nombre es Juan' en inglés?",
                        "answer": "my name is juan",
                        "hint": "My name __ Juan"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Qué significa 'How are you?'",
                        "options": ["¿Cómo te llamas?", "¿Cómo estás?", "¿De dónde eres?", "¿Cuántos años tienes?"],
                        "answer": 1,
                        "hint": "'How' significa 'cómo'"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo dices 'Mucho gusto' en inglés?",
                        "answer": "nice to meet you",
                        "hint": "Nice to ____ you"
                    },
                    {
                        "type": "multiple",
                        "question": "'I'm from Mexico' significa:",
                        "options": ["Voy a México", "Soy de México", "Estoy en México", "Me gusta México"],
                        "answer": 1,
                        "hint": "'from' indica origen"
                    },
                    {
                        "type": "order",
                        "question": "Ordena las palabras: name / is / My / Carlos",
                        "answer": "my name is carlos",
                        "hint": "Empieza con 'My'"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo preguntas '¿De dónde eres?' en inglés?",
                        "answer": "where are you from",
                        "hint": "Where ___ you ___?"
                    },
                    {
                        "type": "fill",
                        "question": "Completa: I ___ 25 years old (Tengo 25 años)",
                        "answer": "am",
                        "hint": "El verbo 'ser' para 'I' es..."
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es la contracción de 'I am'?",
                        "options": ["I'll", "I'm", "I've", "I'd"],
                        "answer": 1,
                        "hint": "Es la más común y corta"
                    },
                ]
            },
            {
                "title": "Números y Colores",
                "lesson": """
📖 LECCIÓN: Números (Numbers) y Colores (Colors)

🔢 NÚMEROS DEL 1 AL 20:
  1 - one       6 - six        11 - eleven     16 - sixteen
  2 - two       7 - seven      12 - twelve     17 - seventeen
  3 - three     8 - eight      13 - thirteen   18 - eighteen
  4 - four      9 - nine       14 - fourteen   19 - nineteen
  5 - five      10 - ten       15 - fifteen    20 - twenty

🔢 DECENAS:
  30 - thirty   50 - fifty     70 - seventy    90 - ninety
  40 - forty    60 - sixty     80 - eighty     100 - one hundred

📝 REGLA: Para números compuestos, usa guión:
  21 = twenty-one, 35 = thirty-five, 99 = ninety-nine

🎨 COLORES BÁSICOS:
  Red (rojo)         Blue (azul)        Green (verde)
  Yellow (amarillo)  Orange (naranja)   Purple (morado)
  Pink (rosa)        Black (negro)      White (blanco)
  Brown (marrón)     Gray (gris)

💡 CONSEJO: Practica contando objetos a tu alrededor en inglés.
""",
                "vocabulary": [
                    ("One, two, three", "Uno, dos, tres", "uan, tu, zri"),
                    ("Four, five, six", "Cuatro, cinco, seis", "for, fáiv, siks"),
                    ("Seven, eight, nine, ten", "Siete, ocho, nueve, diez", "seven, éit, náin, ten"),
                    ("Red", "Rojo", "red"),
                    ("Blue", "Azul", "blu"),
                    ("Green", "Verde", "grin"),
                    ("Yellow", "Amarillo", "iélou"),
                    ("Black", "Negro", "blak"),
                    ("White", "Blanco", "uáit"),
                    ("Orange", "Naranja", "óranch"),
                ],
                "exercises": [
                    {
                        "type": "translate",
                        "question": "¿Cómo se escribe el número 15 en inglés?",
                        "answer": "fifteen",
                        "hint": "Es 'five' + 'teen'"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'azul' en inglés?",
                        "answer": "blue",
                        "hint": "Suena como 'blu'"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuánto es 'twenty + five'?",
                        "options": ["twenty-four", "twenty-five", "twenty-six", "fifteen"],
                        "answer": 1,
                        "hint": "20 + 5 = ?"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'negro' en inglés?",
                        "answer": "black",
                        "hint": "Empieza con 'Bl'"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Qué color es 'green'?",
                        "options": ["Gris", "Verde", "Marrón", "Naranja"],
                        "answer": 1,
                        "hint": "Es el color de la hierba"
                    },
                    {
                        "type": "translate",
                        "question": "Escribe el número 100 en inglés:",
                        "answer": "one hundred",
                        "hint": "One _______"
                    },
                    {
                        "type": "fill",
                        "question": "Completa: thi___teen (13)",
                        "answer": "r",
                        "hint": "three → thir..."
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cómo se escribe 40 en inglés?",
                        "options": ["fourty", "forty", "forteen", "fourteen"],
                        "answer": 1,
                        "hint": "Cuidado: NO tiene 'u'"
                    },
                ]
            },
            {
                "title": "Artículos y Pronombres",
                "lesson": """
📖 LECCIÓN: Artículos y Pronombres (Articles & Pronouns)

📌 ARTÍCULOS:
  • "a" / "an" → un, una (indefinido, singular)
    - "a" antes de consonante: a book, a car, a dog
    - "an" antes de vocal: an apple, an egg, an umbrella

  • "the" → el, la, los, las (definido)
    - the book (el libro), the cars (los coches)
    - Se usa cuando hablamos de algo específico

👤 PRONOMBRES PERSONALES:
  I      → Yo               We    → Nosotros/as
  You    → Tú / Usted       You   → Ustedes / Vosotros
  He     → Él               They  → Ellos / Ellas
  She    → Ella
  It     → Ello (cosas/animales)

🔑 PUNTOS IMPORTANTES:
  • "I" (yo) SIEMPRE se escribe en mayúscula
  • "You" es tanto singular como plural
  • "It" se usa para cosas, animales y el clima:
    "It is raining" (Está lloviendo)
  • En inglés NO existe género en los artículos:
    "the" = el, la, los, las (¡solo una palabra!)

💡 CONSEJO: Señala objetos y di "This is a ___" o "This is the ___"
""",
                "vocabulary": [
                    ("I", "Yo", "ái"),
                    ("You", "Tú / Usted", "iú"),
                    ("He", "Él", "ji"),
                    ("She", "Ella", "shi"),
                    ("It", "Ello (cosa/animal)", "it"),
                    ("We", "Nosotros", "uí"),
                    ("They", "Ellos/Ellas", "déi"),
                    ("A / An", "Un / Una", "a / an"),
                    ("The", "El / La / Los / Las", "de"),
                    ("This is...", "Esto es...", "dis is"),
                ],
                "exercises": [
                    {
                        "type": "multiple",
                        "question": "¿Qué artículo va antes de 'apple'?",
                        "options": ["a", "an", "the", "ninguno"],
                        "answer": 1,
                        "hint": "'Apple' empieza con vocal"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Qué pronombre usas para hablar de un perro?",
                        "options": ["he", "she", "it", "they"],
                        "answer": 2,
                        "hint": "Para animales usamos..."
                    },
                    {
                        "type": "fill",
                        "question": "Completa: ___ am a student (Yo soy un estudiante)",
                        "answer": "i",
                        "hint": "El pronombre para 'yo'"
                    },
                    {
                        "type": "multiple",
                        "question": "'They are happy' significa:",
                        "options": ["Él está feliz", "Ella está feliz", "Nosotros estamos felices", "Ellos están felices"],
                        "answer": 3,
                        "hint": "'They' es plural"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo dices 'Ella es doctora' en inglés?",
                        "answer": "she is a doctor",
                        "hint": "She ___ a doctor"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": ["a umbrella", "an umbrella", "the an umbrella", "a an umbrella"],
                        "answer": 1,
                        "hint": "'Umbrella' empieza con vocal"
                    },
                    {
                        "type": "fill",
                        "question": "Completa: ___ is a book (Esto es un libro)",
                        "answer": "this",
                        "hint": "This / That → esto / eso"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo dices 'Nosotros somos amigos' en inglés?",
                        "answer": "we are friends",
                        "hint": "We ___ friends"
                    },
                ]
            },
            {
                "title": "El Verbo 'To Be' (Ser/Estar)",
                "lesson": """
📖 LECCIÓN: El Verbo TO BE (Ser / Estar)

El verbo más importante del inglés. Significa tanto "ser" como "estar".

✅ FORMA AFIRMATIVA:
  I am        (yo soy/estoy)         → I'm
  You are     (tú eres/estás)        → You're
  He is       (él es/está)           → He's
  She is      (ella es/está)         → She's
  It is       (ello es/está)         → It's
  We are      (nosotros somos/estamos) → We're
  They are    (ellos son/están)      → They're

❌ FORMA NEGATIVA (añade "not"):
  I am not → I'm not
  You are not → You aren't
  He is not → He isn't
  She is not → She isn't

❓ FORMA INTERROGATIVA (invierte el orden):
  Am I...?     Are you...?    Is he...?
  Is she...?   Are we...?     Are they...?

🗣️ EJEMPLOS:
  "I am happy"        → Estoy feliz
  "She is a teacher"  → Ella es profesora
  "They are not here" → Ellos no están aquí
  "Are you ready?"    → ¿Estás listo?
  "Is it cold?"       → ¿Hace frío?

💡 CONSEJO: Practica haciendo oraciones sobre ti y tu familia.
""",
                "vocabulary": [
                    ("I am / I'm", "Yo soy / Yo estoy", "ai am / áim"),
                    ("You are / You're", "Tú eres / estás", "iu ar / iór"),
                    ("He is / He's", "Él es / está", "ji is / jis"),
                    ("She is / She's", "Ella es / está", "shi is / shis"),
                    ("It is / It's", "Ello es / está", "it is / its"),
                    ("We are / We're", "Nosotros somos", "ui ar / uír"),
                    ("They are / They're", "Ellos son/están", "déi ar / déir"),
                    ("Am not / Isn't / Aren't", "No soy / No es / No son", "am not / ísnt / árnt"),
                    ("Happy", "Feliz", "jápi"),
                    ("Ready", "Listo/a", "rédi"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "Completa: She ___ a teacher (Ella es profesora)",
                        "answer": "is",
                        "hint": "She + ?"
                    },
                    {
                        "type": "fill",
                        "question": "Completa: They ___ happy (Ellos están felices)",
                        "answer": "are",
                        "hint": "They + ?"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Yo no estoy listo'",
                        "answer": "i am not ready",
                        "hint": "I am ___ ready"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es la contracción de 'We are'?",
                        "options": ["We'll", "We'd", "We're", "We've"],
                        "answer": 2,
                        "hint": "Are → 're"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cómo preguntas '¿Es él doctor?'",
                        "options": ["He is a doctor?", "Is he a doctor?", "Does he a doctor?", "He a doctor is?"],
                        "answer": 1,
                        "hint": "En preguntas, el verbo va primero"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: '¿Estás bien?'",
                        "answer": "are you ok",
                        "hint": "Are you ___?"
                    },
                    {
                        "type": "fill",
                        "question": "Completa: I ___ not tired (No estoy cansado)",
                        "answer": "am",
                        "hint": "I + ?"
                    },
                    {
                        "type": "order",
                        "question": "Ordena: is / It / cold / today",
                        "answer": "it is cold today",
                        "hint": "Sujeto + verbo + adjetivo + tiempo"
                    },
                ]
            },
        ]
    },

    "A2": {
        "name": "Elemental",
        "description": "Amplía tu vocabulario y aprende tiempos verbales básicos.",
        "units": [
            {
                "title": "Presente Simple",
                "lesson": """
📖 LECCIÓN: Presente Simple (Simple Present)

Se usa para hábitos, rutinas y verdades generales.

✅ ESTRUCTURA:
  Sujeto + verbo (base) + complemento
  • I/You/We/They + verbo base: "I work", "They play"
  • He/She/It + verbo + s/es: "He works", "She plays"

📝 REGLAS PARA HE/SHE/IT:
  • Mayoría: añade -s → work → works, eat → eats
  • Verbos en -s, -sh, -ch, -x, -o: añade -es → go → goes, wash → washes
  • Verbos en consonante + y: cambia y por -ies → study → studies

❌ NEGATIVO: Sujeto + do/does + not + verbo base
  • "I do not (don't) like coffee"
  • "She does not (doesn't) speak French"

❓ PREGUNTA: Do/Does + sujeto + verbo base?
  • "Do you like music?"
  • "Does he play tennis?"

🗣️ PALABRAS DE FRECUENCIA:
  always (siempre)    usually (generalmente)
  often (a menudo)    sometimes (a veces)
  rarely (raramente)  never (nunca)

💡 CONSEJO: Describe tu rutina diaria en inglés.
""",
                "vocabulary": [
                    ("I work", "Yo trabajo", "ai uork"),
                    ("She studies", "Ella estudia", "shi stádis"),
                    ("They play", "Ellos juegan", "déi pléi"),
                    ("Do you like...?", "¿Te gusta...?", "du iu láik"),
                    ("He doesn't eat", "Él no come", "ji dásnt it"),
                    ("Always", "Siempre", "ólweis"),
                    ("Sometimes", "A veces", "sámtaims"),
                    ("Never", "Nunca", "néver"),
                    ("Every day", "Cada día", "évri dei"),
                    ("Usually", "Generalmente", "iúshuali"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "She _____ (play) tennis every Saturday.",
                        "answer": "plays",
                        "hint": "He/She/It + verbo + s"
                    },
                    {
                        "type": "fill",
                        "question": "They _____ (not/like) coffee. (forma completa)",
                        "answer": "do not like",
                        "hint": "They + do not + verbo base"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": ["He go to school", "He goes to school", "He gos to school", "He going to school"],
                        "answer": 1,
                        "hint": "Go termina en -o, así que añade -es"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: '¿Hablas inglés?'",
                        "answer": "do you speak english",
                        "hint": "Do you _____ English?"
                    },
                    {
                        "type": "fill",
                        "question": "He _____ (study) English every day.",
                        "answer": "studies",
                        "hint": "Consonante + y → -ies"
                    },
                    {
                        "type": "multiple",
                        "question": "'She doesn't work on Sundays' significa:",
                        "options": [
                            "Ella trabaja los domingos",
                            "Ella no trabaja los domingos",
                            "¿Ella trabaja los domingos?",
                            "Ella trabajará los domingos"
                        ],
                        "answer": 1,
                        "hint": "doesn't = does not (negativo)"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Yo siempre como a las 2'",
                        "answer": "i always eat at 2",
                        "hint": "I always ___ at 2"
                    },
                    {
                        "type": "order",
                        "question": "Ordena: Does / like / she / music / ?",
                        "answer": "does she like music",
                        "hint": "Does + sujeto + verbo + complemento"
                    },
                ]
            },
            {
                "title": "Presente Continuo",
                "lesson": """
📖 LECCIÓN: Presente Continuo (Present Continuous)

Se usa para acciones que están ocurriendo AHORA MISMO.

✅ ESTRUCTURA: Sujeto + am/is/are + verbo-ING

  I am eating        → Estoy comiendo
  You are reading    → Estás leyendo
  He is working      → Él está trabajando
  She is sleeping    → Ella está durmiendo
  We are studying    → Estamos estudiando
  They are playing   → Ellos están jugando

📝 REGLAS PARA AÑADIR -ING:
  • General: verbo + ing → eat → eating, read → reading
  • Termina en -e: quita la e → make → making, write → writing
  • CVC (consonante-vocal-consonante corta): duplica → run → running, sit → sitting

❌ NEGATIVO: Sujeto + am/is/are + NOT + verbo-ing
  • "I'm not sleeping"
  • "She isn't working"

❓ PREGUNTA: Am/Is/Are + sujeto + verbo-ing?
  • "Are you studying?"
  • "Is he coming?"

🗣️ PALABRAS CLAVE:
  now (ahora)         right now (ahora mismo)
  at the moment (en este momento)
  currently (actualmente)

💡 CONSEJO: Describe lo que ves a tu alrededor usando "-ing".
""",
                "vocabulary": [
                    ("I am eating", "Estoy comiendo", "aim íting"),
                    ("She is reading", "Ella está leyendo", "shi is ríding"),
                    ("They are playing", "Ellos están jugando", "déi ar pléiing"),
                    ("He is working", "Él está trabajando", "ji is uórking"),
                    ("We are studying", "Estamos estudiando", "uí ar stádiing"),
                    ("Now", "Ahora", "náu"),
                    ("Right now", "Ahora mismo", "ráit náu"),
                    ("At the moment", "En este momento", "at de móment"),
                    ("Running", "Corriendo", "ráning"),
                    ("Writing", "Escribiendo", "ráiting"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "She is _____ (read) a book right now.",
                        "answer": "reading",
                        "hint": "read + ing"
                    },
                    {
                        "type": "fill",
                        "question": "He is _____ (make) dinner.",
                        "answer": "making",
                        "hint": "make → quita la 'e' + ing"
                    },
                    {
                        "type": "fill",
                        "question": "They are _____ (run) in the park.",
                        "answer": "running",
                        "hint": "run → duplica la 'n' + ing"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Estoy estudiando inglés'",
                        "answer": "i am studying english",
                        "hint": "I am ________ English"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuándo usamos el Presente Continuo?",
                        "options": [
                            "Para hábitos",
                            "Para acciones pasadas",
                            "Para acciones que pasan ahora",
                            "Para planes futuros lejanos"
                        ],
                        "answer": 2,
                        "hint": "NOW / RIGHT NOW / AT THE MOMENT"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": [
                            "She is writeing",
                            "She is writing",
                            "She is writting",
                            "She is writting"
                        ],
                        "answer": 1,
                        "hint": "write → quita la 'e', añade -ing"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: '¿Estás trabajando?'",
                        "answer": "are you working",
                        "hint": "Are you _______?"
                    },
                    {
                        "type": "fill",
                        "question": "I ___ not sleeping. (forma completa de 'am')",
                        "answer": "am",
                        "hint": "I + ?"
                    },
                ]
            },
            {
                "title": "La Familia y Descripciones",
                "lesson": """
📖 LECCIÓN: La Familia (The Family) y Adjetivos

👨‍👩‍👧‍👦 MIEMBROS DE LA FAMILIA:
  father (padre)        mother (madre)
  brother (hermano)     sister (hermana)
  son (hijo)            daughter (hija)
  grandfather (abuelo)  grandmother (abuela)
  uncle (tío)           aunt (tía)
  cousin (primo/a)      husband (esposo)
  wife (esposa)         parents (padres)
  children (hijos)

📝 ADJETIVOS COMUNES:
  tall (alto)    short (bajo/corto)   big (grande)    small (pequeño)
  old (viejo)    young (joven)        new (nuevo)     happy (feliz)
  sad (triste)   beautiful (hermoso)  ugly (feo)      smart (inteligente)
  funny (gracioso)  kind (amable)     strong (fuerte) fast (rápido)

🔑 REGLA: En inglés, el adjetivo va ANTES del sustantivo:
  ✅ "a big house" (una casa grande)
  ❌ "a house big"

  ✅ "She is a beautiful woman"
  ✅ "He is tall"

💡 CONSEJO: Describe a tu familia en inglés usando adjetivos.
   "My mother is kind. My brother is tall and funny."
""",
                "vocabulary": [
                    ("Father / Mother", "Padre / Madre", "fáder / máder"),
                    ("Brother / Sister", "Hermano / Hermana", "bráder / síster"),
                    ("Son / Daughter", "Hijo / Hija", "san / dóter"),
                    ("Husband / Wife", "Esposo / Esposa", "jásband / uáif"),
                    ("Tall", "Alto", "tol"),
                    ("Short", "Bajo / Corto", "short"),
                    ("Beautiful", "Hermoso/a", "biútiful"),
                    ("Smart", "Inteligente", "smart"),
                    ("Kind", "Amable", "káind"),
                    ("Funny", "Gracioso/a", "fáni"),
                ],
                "exercises": [
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'hermano' en inglés?",
                        "answer": "brother",
                        "hint": "Empieza con 'Br'"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": ["A house big", "A big house", "Big a house", "House a big"],
                        "answer": 1,
                        "hint": "En inglés, el adjetivo va ANTES"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Mi madre es amable'",
                        "answer": "my mother is kind",
                        "hint": "My mother ___ kind"
                    },
                    {
                        "type": "multiple",
                        "question": "'Grandmother' significa:",
                        "options": ["Tía", "Prima", "Abuela", "Suegra"],
                        "answer": 2,
                        "hint": "Grand + mother"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo se dice 'hija' en inglés?",
                        "answer": "daughter",
                        "hint": "Suena como 'dóter'"
                    },
                    {
                        "type": "fill",
                        "question": "He is a _____ man. (inteligente)",
                        "answer": "smart",
                        "hint": "Empieza con 'sm'"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Ellos son jóvenes y fuertes'",
                        "answer": "they are young and strong",
                        "hint": "They are _____ and _____"
                    },
                    {
                        "type": "multiple",
                        "question": "'Children' es el plural de:",
                        "options": ["child", "children", "childs", "kid"],
                        "answer": 0,
                        "hint": "Es un plural irregular"
                    },
                ]
            },
        ]
    },

    "B1": {
        "name": "Intermedio",
        "description": "Domina tiempos verbales pasados, futuro y conversaciones más complejas.",
        "units": [
            {
                "title": "Pasado Simple",
                "lesson": """
📖 LECCIÓN: Pasado Simple (Simple Past)

Se usa para acciones completadas en el pasado.

✅ VERBOS REGULARES: añade -ED
  work → worked    play → played    study → studied
  live → lived     stop → stopped   try → tried

📝 REGLAS PARA -ED:
  • General: + ed → worked, cleaned
  • Termina en -e: + d → lived, danced
  • Consonante + y: cambia y por -ied → studied, tried
  • CVC corta: duplica + ed → stopped, planned

⚠️ VERBOS IRREGULARES (debes memorizarlos):
  go → went        come → came       eat → ate
  see → saw        have → had        do → did
  make → made      take → took       get → got
  say → said       give → gave       know → knew
  think → thought  buy → bought      bring → brought
  write → wrote    read → read       speak → spoke
  find → found     tell → told       begin → began

❌ NEGATIVO: Sujeto + did not (didn't) + verbo BASE
  "I didn't go" (NOT "I didn't went")

❓ PREGUNTA: Did + sujeto + verbo BASE?
  "Did you eat?" (NOT "Did you ate?")

🗣️ PALABRAS CLAVE: yesterday, last week/month/year, ago, in 2020

💡 CONSEJO: Cuenta qué hiciste ayer usando el pasado simple.
""",
                "vocabulary": [
                    ("I went", "Yo fui", "ai uent"),
                    ("She came", "Ella vino", "shi kéim"),
                    ("They ate", "Ellos comieron", "déi éit"),
                    ("He saw", "Él vio", "ji so"),
                    ("We had", "Nosotros tuvimos", "ui jad"),
                    ("I didn't know", "Yo no sabía", "ai dídnt nóu"),
                    ("Did you see?", "¿Viste?", "did iu si"),
                    ("Yesterday", "Ayer", "iésterdei"),
                    ("Last week", "La semana pasada", "last uík"),
                    ("...ago", "Hace...", "agóu"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "She _____ (go) to school yesterday.",
                        "answer": "went",
                        "hint": "go → ?"
                    },
                    {
                        "type": "fill",
                        "question": "They _____ (eat) pizza last night.",
                        "answer": "ate",
                        "hint": "eat → ?"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": ["I didn't went", "I didn't go", "I didn't goes", "I not went"],
                        "answer": 1,
                        "hint": "Después de 'didn't' va el verbo BASE"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: '¿Viste la película?'",
                        "answer": "did you see the movie",
                        "hint": "Did you ___ the movie?"
                    },
                    {
                        "type": "fill",
                        "question": "He _____ (buy) a new car last month.",
                        "answer": "bought",
                        "hint": "buy → ?"
                    },
                    {
                        "type": "fill",
                        "question": "We _____ (play) football yesterday.",
                        "answer": "played",
                        "hint": "Regular: play + ed"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Ella no vino a la fiesta'",
                        "answer": "she didn't come to the party",
                        "hint": "She didn't _____ to the party"
                    },
                    {
                        "type": "multiple",
                        "question": "El pasado de 'write' es:",
                        "options": ["writed", "writted", "wrote", "written"],
                        "answer": 2,
                        "hint": "Es un verbo irregular"
                    },
                ]
            },
            {
                "title": "Futuro con Will y Going to",
                "lesson": """
📖 LECCIÓN: Futuro (Future: Will & Going to)

Hay dos formas principales de expresar el futuro:

🔮 WILL + verbo base (decisiones espontáneas, promesas, predicciones)
  ✅ "I will help you" → Te ayudaré
  ✅ "It will rain tomorrow" → Lloverá mañana
  ❌ "I will not (won't) forget" → No olvidaré
  ❓ "Will you come?" → ¿Vendrás?

  Contracción: I'll, you'll, he'll, she'll, we'll, they'll

📋 GOING TO + verbo base (planes, intenciones, evidencia)
  ✅ "I am going to study medicine" → Voy a estudiar medicina
  ✅ "Look! It's going to rain" → ¡Mira! Va a llover
  ❌ "She isn't going to come" → Ella no va a venir
  ❓ "Are you going to travel?" → ¿Vas a viajar?

🔑 ¿CUÁNDO USAR CUÁL?
  WILL:
  • Decisiones del momento: "I'll have the pizza" (pido la pizza)
  • Promesas: "I'll always love you"
  • Predicciones sin evidencia: "I think it will be sunny"

  GOING TO:
  • Planes hechos antes: "I'm going to visit Paris next month"
  • Predicciones con evidencia: "She's going to have a baby" (se ve)

💡 CONSEJO: Escribe 5 planes que tengas (going to) y 5 predicciones (will).
""",
                "vocabulary": [
                    ("I will / I'll", "Yo haré / voy a", "ai uíl / áil"),
                    ("She will come", "Ella vendrá", "shi uíl kam"),
                    ("Will not / Won't", "No + futuro", "uíl not / uónt"),
                    ("Going to", "Ir a (hacer algo)", "góing tu"),
                    ("I'm going to study", "Voy a estudiar", "áim góing tu stádi"),
                    ("Tomorrow", "Mañana", "tumórou"),
                    ("Next week", "La próxima semana", "nekst uík"),
                    ("Soon", "Pronto", "sun"),
                    ("Maybe", "Quizás", "méibi"),
                    ("I promise", "Prometo", "ai prómis"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "I _____ help you with your homework. (promesa)",
                        "answer": "will",
                        "hint": "Para promesas usamos..."
                    },
                    {
                        "type": "fill",
                        "question": "She is _____ to travel to Japan next year.",
                        "answer": "going",
                        "hint": "Para planes usamos 'going to'"
                    },
                    {
                        "type": "multiple",
                        "question": "'Won't' es la contracción de:",
                        "options": ["would not", "will not", "was not", "were not"],
                        "answer": 1,
                        "hint": "will + not = ?"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Voy a estudiar inglés mañana'",
                        "answer": "i am going to study english tomorrow",
                        "hint": "I am going to _____ English _____"
                    },
                    {
                        "type": "multiple",
                        "question": "Alguien toca la puerta. Dices: '___ get it!'",
                        "options": ["I'm going to", "I'll", "I going to", "I going"],
                        "answer": 1,
                        "hint": "Decisión espontánea → will"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: '¿Vendrás a la fiesta?'",
                        "answer": "will you come to the party",
                        "hint": "Will you _____ to the party?"
                    },
                    {
                        "type": "fill",
                        "question": "They _____ (not/will) arrive on time. (contracción)",
                        "answer": "won't",
                        "hint": "will not = ?"
                    },
                    {
                        "type": "multiple",
                        "question": "'I'm going to be a doctor' es:",
                        "options": [
                            "Decisión del momento",
                            "Un plan/intención",
                            "Una promesa",
                            "Una predicción sin evidencia"
                        ],
                        "answer": 1,
                        "hint": "Going to = planes decididos antes"
                    },
                ]
            },
            {
                "title": "Verbos Modales Básicos",
                "lesson": """
📖 LECCIÓN: Verbos Modales (Modal Verbs)

Los modales son verbos auxiliares especiales.
NO cambian con he/she/it (sin -s).
Siempre van seguidos del verbo en forma base.

🔑 MODALES PRINCIPALES:

  CAN (poder / saber hacer algo)
  "I can swim" → Sé nadar
  "Can you help me?" → ¿Puedes ayudarme?
  "I can't drive" → No sé conducir

  COULD (podía / podría)
  "I could run fast when I was young" → Podía correr rápido
  "Could you open the window?" → ¿Podrías abrir la ventana?

  MUST (deber / tener que)
  "You must study" → Debes estudiar
  "You must not cheat" → No debes hacer trampa

  SHOULD (debería)
  "You should rest" → Deberías descansar
  "You shouldn't eat so much" → No deberías comer tanto

  MAY / MIGHT (podría ser / quizás)
  "It may rain" → Puede que llueva
  "She might come later" → Quizás venga más tarde

  HAVE TO (tener que) - no es modal pero funciona similar
  "I have to work tomorrow" → Tengo que trabajar mañana
  "She has to study" → Ella tiene que estudiar

💡 CONSEJO: Los modales no llevan "to" después (excepto have to).
   ✅ "I can swim" ❌ "I can to swim"
""",
                "vocabulary": [
                    ("Can", "Poder / Saber hacer", "kan"),
                    ("Can't", "No poder", "kant"),
                    ("Could", "Podía / Podría", "kud"),
                    ("Must", "Deber", "mast"),
                    ("Should", "Debería", "shud"),
                    ("May / Might", "Quizás / Puede que", "méi / máit"),
                    ("Have to", "Tener que", "jaf tu"),
                    ("Don't have to", "No tener que (no es necesario)", "dont jaf tu"),
                    ("Must not", "No deber (prohibido)", "mast not"),
                    ("Shouldn't", "No debería", "shúdnt"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "She _____ speak three languages. (sabe)",
                        "answer": "can",
                        "hint": "Para habilidades usamos..."
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": ["You should to rest", "You should rest", "You should resting", "You should rests"],
                        "answer": 1,
                        "hint": "Después de un modal va el verbo BASE"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Debes estudiar más'",
                        "answer": "you must study more",
                        "hint": "You must _____ more"
                    },
                    {
                        "type": "multiple",
                        "question": "'You don't have to come' significa:",
                        "options": [
                            "No debes venir (prohibido)",
                            "No es necesario que vengas",
                            "No puedes venir",
                            "No vienes"
                        ],
                        "answer": 1,
                        "hint": "don't have to = no es necesario"
                    },
                    {
                        "type": "fill",
                        "question": "You _____ smoke here. It's prohibited. (no deber)",
                        "answer": "must not",
                        "hint": "Prohibición fuerte"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: '¿Podrías ayudarme?'",
                        "answer": "could you help me",
                        "hint": "Could you _____ me?"
                    },
                    {
                        "type": "fill",
                        "question": "It _____ rain later. (quizás)",
                        "answer": "might",
                        "hint": "Para posibilidad usamos may/might"
                    },
                    {
                        "type": "multiple",
                        "question": "'She has to work' es similar a:",
                        "options": ["She can work", "She must work", "She will work", "She should work"],
                        "answer": 1,
                        "hint": "have to ≈ must (obligación)"
                    },
                ]
            },
        ]
    },

    "B2": {
        "name": "Intermedio Alto",
        "description": "Perfecciona tu gramática con condicionales, voz pasiva y phrasal verbs.",
        "units": [
            {
                "title": "Condicionales (If clauses)",
                "lesson": """
📖 LECCIÓN: Los Condicionales (Conditionals)

Los condicionales expresan situaciones hipotéticas y sus consecuencias.

🔵 ZERO CONDITIONAL (verdades generales / hechos científicos)
  If + presente simple, presente simple
  "If you heat water to 100°C, it boils."
  "If I eat too much, I feel sick."

🟢 FIRST CONDITIONAL (situaciones reales / probables en el futuro)
  If + presente simple, will + verbo base
  "If it rains, I will stay home."
  "If you study hard, you will pass the exam."

🟡 SECOND CONDITIONAL (situaciones hipotéticas / improbables)
  If + pasado simple, would + verbo base
  "If I had money, I would travel the world."
  "If I were you, I would accept the job."
  ⚠️ Se usa "were" para todos (If I were, If he were...)

🔴 THIRD CONDITIONAL (situaciones imposibles / pasado que no ocurrió)
  If + past perfect, would have + participio
  "If I had studied, I would have passed."
  "If she had known, she would have come."

💡 CONSEJO: Recuerda → Real futuro = 1st, Hipotético = 2nd, Imposible pasado = 3rd
""",
                "vocabulary": [
                    ("If", "Si (condicional)", "if"),
                    ("Would", "Haría / -ría", "wud"),
                    ("Would have", "Habría", "wud jav"),
                    ("Could have", "Podría haber", "kud jav"),
                    ("Should have", "Debería haber", "shud jav"),
                    ("Unless", "A menos que", "anlés"),
                    ("In case", "En caso de que", "in kéis"),
                    ("As long as", "Siempre y cuando", "as long as"),
                    ("Provided that", "Siempre que", "prováided dat"),
                    ("Otherwise", "De lo contrario", "áderwaiz"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "If it rains, I _____ (stay) home.",
                        "answer": "will stay",
                        "hint": "1st conditional: will + verbo base"
                    },
                    {
                        "type": "fill",
                        "question": "If I _____ (be) rich, I would travel the world.",
                        "answer": "were",
                        "hint": "2nd conditional: se usa 'were' para todos"
                    },
                    {
                        "type": "multiple",
                        "question": "'If I had studied, I would have passed' es:",
                        "options": ["Zero conditional", "First conditional", "Second conditional", "Third conditional"],
                        "answer": 3,
                        "hint": "Habla de un pasado que NO ocurrió"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Si tuviera tiempo, aprendería japonés'",
                        "answer": "if i had time i would learn japanese",
                        "hint": "If I had time, I would..."
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál es correcta?",
                        "options": [
                            "If I will see her, I tell her",
                            "If I see her, I will tell her",
                            "If I saw her, I will tell her",
                            "If I see her, I would tell her"
                        ],
                        "answer": 1,
                        "hint": "1st conditional: If + presente, will + base"
                    },
                    {
                        "type": "fill",
                        "question": "If she had known, she would _____ come. (participio de have)",
                        "answer": "have",
                        "hint": "would + have + participio"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Si llueve, me quedaré en casa'",
                        "answer": "if it rains i will stay home",
                        "hint": "If it rains, I will..."
                    },
                    {
                        "type": "multiple",
                        "question": "'If you heat water, it boils' es un ejemplo de:",
                        "options": ["Zero conditional", "First conditional", "Second conditional", "Third conditional"],
                        "answer": 0,
                        "hint": "Es un hecho científico / verdad general"
                    },
                ]
            },
            {
                "title": "Phrasal Verbs Esenciales",
                "lesson": """
📖 LECCIÓN: Phrasal Verbs (Verbos Compuestos)

Son verbos + preposición/adverbio que crean un significado NUEVO.
¡Son MUY comunes en inglés cotidiano!

📚 PHRASAL VERBS MÁS USADOS:

  LOOK:
  look for    → buscar         "I'm looking for my keys"
  look after  → cuidar         "She looks after her children"
  look up     → buscar (info)  "Look it up in the dictionary"
  look forward to → esperar con ganas "I look forward to seeing you"

  GET:
  get up      → levantarse     "I get up at 7 AM"
  get along   → llevarse bien  "We get along very well"
  get over    → superar        "She got over the breakup"
  get back    → regresar       "When did you get back?"

  TURN:
  turn on     → encender       "Turn on the light"
  turn off    → apagar         "Turn off the TV"
  turn up     → subir (volumen) "Turn up the music"
  turn down   → bajar / rechazar "She turned down the offer"

  GIVE:
  give up     → rendirse       "Don't give up!"
  give back   → devolver       "Give me back my book"

  COME / GO:
  come back   → regresar       "Come back soon!"
  come up with → inventar/idear "He came up with a great idea"
  go on       → continuar      "Go on, I'm listening"
  go out      → salir          "Let's go out tonight"

💡 CONSEJO: Aprende phrasal verbs en contexto, no de listas.
""",
                "vocabulary": [
                    ("Look for", "Buscar", "luk for"),
                    ("Look after", "Cuidar", "luk áfter"),
                    ("Get up", "Levantarse", "get ap"),
                    ("Get along", "Llevarse bien", "get alóng"),
                    ("Turn on / off", "Encender / Apagar", "tern on / of"),
                    ("Give up", "Rendirse", "giv ap"),
                    ("Come back", "Regresar", "kam bak"),
                    ("Go out", "Salir", "gou áut"),
                    ("Find out", "Descubrir", "fáind áut"),
                    ("Come up with", "Idear / Inventar", "kam ap wid"),
                ],
                "exercises": [
                    {
                        "type": "fill",
                        "question": "I'm looking _____ my keys. Have you seen them?",
                        "answer": "for",
                        "hint": "look ___ = buscar"
                    },
                    {
                        "type": "fill",
                        "question": "Don't give _____! You can do it!",
                        "answer": "up",
                        "hint": "give ___ = rendirse"
                    },
                    {
                        "type": "multiple",
                        "question": "'Turn off the lights' significa:",
                        "options": ["Enciende las luces", "Apaga las luces", "Busca las luces", "Cambia las luces"],
                        "answer": 1,
                        "hint": "turn off = apagar"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Ella cuida a sus hijos'",
                        "answer": "she looks after her children",
                        "hint": "She looks _____ her children"
                    },
                    {
                        "type": "fill",
                        "question": "I get _____ at 6 AM every morning.",
                        "answer": "up",
                        "hint": "get ___ = levantarse"
                    },
                    {
                        "type": "multiple",
                        "question": "'He came up with a great idea' significa:",
                        "options": [
                            "Él vino con una gran idea",
                            "Él se le ocurrió una gran idea",
                            "Él subió con una gran idea",
                            "Él regresó con una gran idea"
                        ],
                        "answer": 1,
                        "hint": "come up with = idear/inventar"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Regresa pronto'",
                        "answer": "come back soon",
                        "hint": "Come _____ soon"
                    },
                    {
                        "type": "fill",
                        "question": "We get _____ very well. (nos llevamos bien)",
                        "answer": "along",
                        "hint": "get _____ = llevarse bien"
                    },
                ]
            },
        ]
    },

    "C1": {
        "name": "Avanzado",
        "description": "Domina estructuras complejas, vocabulario avanzado y expresiones idiomáticas.",
        "units": [
            {
                "title": "Expresiones Idiomáticas",
                "lesson": """
📖 LECCIÓN: Expresiones Idiomáticas (Idioms)

Las expresiones idiomáticas NO se traducen literalmente.
Son fundamentales para sonar natural en inglés.

🗣️ IDIOMS COMUNES:

  "Break the ice" → Romper el hielo (iniciar conversación)
  "Hit the nail on the head" → Dar en el clavo
  "It's a piece of cake" → Es pan comido (muy fácil)
  "Once in a blue moon" → Muy raramente
  "Under the weather" → Sentirse mal / enfermo
  "Cost an arm and a leg" → Costar un ojo de la cara
  "Let the cat out of the bag" → Revelar un secreto
  "Kill two birds with one stone" → Matar dos pájaros de un tiro
  "Burn the midnight oil" → Trabajar/estudiar hasta tarde
  "Bite the bullet" → Aceptar algo difícil con valor
  "The ball is in your court" → Es tu turno de decidir
  "Beat around the bush" → Andarse con rodeos
  "Sit on the fence" → No tomar partido
  "Get cold feet" → Acobardarse
  "Speak of the devil" → Hablando del rey de Roma

🔑 CÓMO USARLOS:
  "The exam was a piece of cake!" (¡El examen fue pan comido!)
  "She let the cat out of the bag about the surprise party."
  "I've been burning the midnight oil to finish this project."

💡 CONSEJO: Aprende 2-3 idioms nuevos por semana y úsalos en oraciones.
""",
                "vocabulary": [
                    ("Piece of cake", "Pan comido / Muy fácil", "pis of kéik"),
                    ("Break the ice", "Romper el hielo", "bréik de áis"),
                    ("Under the weather", "Sentirse mal", "ánder de wéder"),
                    ("Hit the nail on the head", "Dar en el clavo", "jit de néil on de jed"),
                    ("Cost an arm and a leg", "Costar mucho", "kost an arm and a leg"),
                    ("Once in a blue moon", "Muy raramente", "uáns in a blu mun"),
                    ("Beat around the bush", "Andarse con rodeos", "bit aráund de bush"),
                    ("Get cold feet", "Acobardarse", "get kold fit"),
                    ("Bite the bullet", "Aceptar lo difícil", "báit de búlet"),
                    ("Burn the midnight oil", "Trasnochar trabajando", "bern de mídnait oil"),
                ],
                "exercises": [
                    {
                        "type": "multiple",
                        "question": "'It's a piece of cake' significa:",
                        "options": ["Es un pastel", "Es muy fácil", "Es caro", "Es delicioso"],
                        "answer": 1,
                        "hint": "Equivale a 'pan comido'"
                    },
                    {
                        "type": "fill",
                        "question": "She's feeling _____ the weather today. (se siente mal)",
                        "answer": "under",
                        "hint": "_____ the weather = sentirse mal"
                    },
                    {
                        "type": "multiple",
                        "question": "'He beat around the bush' significa:",
                        "options": [
                            "Golpeó un arbusto",
                            "Fue directo al punto",
                            "Se anduvo con rodeos",
                            "Se perdió en el bosque"
                        ],
                        "answer": 2,
                        "hint": "Lo opuesto a 'ir al grano'"
                    },
                    {
                        "type": "translate",
                        "question": "¿Cómo dirías 'Eso cuesta un ojo de la cara' en inglés?",
                        "answer": "that costs an arm and a leg",
                        "hint": "That costs an ___ and a ___"
                    },
                    {
                        "type": "fill",
                        "question": "I got cold _____ before the presentation. (me acobardé)",
                        "answer": "feet",
                        "hint": "Get cold _____ = acobardarse"
                    },
                    {
                        "type": "multiple",
                        "question": "'Once in a blue moon' se refiere a:",
                        "options": ["Siempre", "A menudo", "Muy raramente", "Nunca"],
                        "answer": 2,
                        "hint": "¿Con qué frecuencia hay una 'luna azul'?"
                    },
                    {
                        "type": "fill",
                        "question": "Let's break the _____ with a fun game. (romper el hielo)",
                        "answer": "ice",
                        "hint": "Break the ___ = romper el hielo"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce: 'Estuve trasnochando para terminar el proyecto'",
                        "answer": "i was burning the midnight oil to finish the project",
                        "hint": "I was burning the _______ ___ to finish..."
                    },
                ]
            },
        ]
    },

    "C2": {
        "name": "Experto",
        "description": "Perfecciona tu inglés con matices, registro formal/informal y dominio total.",
        "units": [
            {
                "title": "Registro Formal vs Informal",
                "lesson": """
📖 LECCIÓN: Registro Formal vs Informal

Dominar el inglés significa saber CUÁNDO usar cada registro.

📝 INFORMAL (amigos, familia, redes sociales):
  • Contracciones: I'm, don't, can't, won't
  • Phrasal verbs: put off, turn down, figure out
  • Slang: gonna (going to), wanna (want to), gotta (got to)
  • Lenguaje directo: "Hey!", "What's up?", "No way!"

📝 FORMAL (trabajo, academia, negocios):
  • Sin contracciones: I am, do not, cannot, will not
  • Verbos latinos: postpone (not put off), decline (not turn down)
  • Estructuras pasivas: "It has been decided" vs "We decided"
  • Fórmulas: "I would like to...", "I am writing to..."

🔄 EQUIVALENCIAS INFORMAL → FORMAL:
  ask for → request          help → assist/facilitate
  get → obtain/acquire       need → require
  buy → purchase             start → commence/initiate
  end → terminate/conclude   find out → discover/ascertain
  think about → consider     set up → establish
  go up → increase           go down → decrease
  look into → investigate    deal with → address/handle
  put off → postpone         turn down → decline

📧 EJEMPLO DE EMAIL:
  INFORMAL: "Hey! Just wanted to check if you're coming tomorrow?"
  FORMAL: "Dear Mr. Smith, I am writing to confirm your attendance
           at tomorrow's meeting. Kind regards, [Name]"

💡 CONSEJO: Lee tanto artículos académicos como Twitter/Reddit para
   notar las diferencias de registro en contexto real.
""",
                "vocabulary": [
                    ("Request (formal)", "Solicitar / Pedir", "rikuést"),
                    ("Assist (formal)", "Ayudar / Asistir", "asíst"),
                    ("Obtain (formal)", "Obtener", "obtéin"),
                    ("Require (formal)", "Requerir / Necesitar", "rikuáir"),
                    ("Purchase (formal)", "Comprar / Adquirir", "pérches"),
                    ("Commence (formal)", "Comenzar", "koméns"),
                    ("Terminate (formal)", "Terminar / Finalizar", "términeit"),
                    ("Ascertain (formal)", "Averiguar / Determinar", "aserténn"),
                    ("Nevertheless", "Sin embargo / No obstante", "neverdéles"),
                    ("Furthermore", "Además", "férdermor"),
                ],
                "exercises": [
                    {
                        "type": "multiple",
                        "question": "¿Cuál es la versión formal de 'find out'?",
                        "options": ["look for", "discover", "get", "check out"],
                        "answer": 1,
                        "hint": "Un verbo de origen latino"
                    },
                    {
                        "type": "multiple",
                        "question": "¿Cuál oración es FORMAL?",
                        "options": [
                            "Hey, what's up?",
                            "Gonna check this out later",
                            "I would like to request a meeting",
                            "Can you help me with this stuff?"
                        ],
                        "answer": 2,
                        "hint": "Busca 'would like to' y verbos formales"
                    },
                    {
                        "type": "fill",
                        "question": "Formal de 'buy': The company decided to _____ new equipment.",
                        "answer": "purchase",
                        "hint": "buy → ?"
                    },
                    {
                        "type": "fill",
                        "question": "Formal de 'start': The project will _____ next Monday.",
                        "answer": "commence",
                        "hint": "start → ?"
                    },
                    {
                        "type": "multiple",
                        "question": "'I am writing to inquire about...' es:",
                        "options": ["Informal", "Formal", "Slang", "Neutral"],
                        "answer": 1,
                        "hint": "Es una fórmula típica de emails formales"
                    },
                    {
                        "type": "translate",
                        "question": "Traduce formalmente: 'Necesitamos hablar del problema'",
                        "answer": "we need to address the issue",
                        "hint": "We need to _____ the issue"
                    },
                    {
                        "type": "fill",
                        "question": "_____, the results were inconclusive. (Sin embargo - formal)",
                        "answer": "nevertheless",
                        "hint": "Equivalente formal de 'however'"
                    },
                    {
                        "type": "multiple",
                        "question": "'Gonna' es la forma informal de:",
                        "options": ["going to", "got to", "want to", "have to"],
                        "answer": 0,
                        "hint": "I'm gonna = I'm going to"
                    },
                ]
            },
        ]
    },
}


# ─────────────────────────────────────────────────────────
# SISTEMA DE PROGRESO
# ─────────────────────────────────────────────────────────

def create_new_progress():
    """Crea un nuevo archivo de progreso."""
    return {
        "version": VERSION,
        "created_at": datetime.now().isoformat(),
        "last_session": datetime.now().isoformat(),
        "current_level": "A1",
        "current_unit": 0,
        "total_score": 0,
        "total_exercises": 0,
        "total_correct": 0,
        "sessions_count": 0,
        "time_spent_minutes": 0,
        "completed_units": [],
        "unit_scores": {},
        "vocabulary_mastered": [],
        "streak_days": 0,
        "last_study_date": None,
        "achievements": [],
    }


def save_progress(progress):
    """Guarda el progreso automáticamente."""
    progress["last_session"] = datetime.now().isoformat()
    try:
        with open(SAVE_FILE, 'w', encoding='utf-8') as f:
            json.dump(progress, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(colored(f"⚠️ Error al guardar: {e}", Colors.RED))


def load_progress():
    """Carga el progreso guardado."""
    try:
        with open(SAVE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def check_streak(progress):
    """Verifica y actualiza la racha de días."""
    today = datetime.now().date().isoformat()
    last = progress.get("last_study_date")
    if last:
        from datetime import timedelta
        last_date = datetime.fromisoformat(last).date()
        today_date = datetime.now().date()
        diff = (today_date - last_date).days
        if diff == 1:
            progress["streak_days"] += 1
        elif diff > 1:
            progress["streak_days"] = 1
    else:
        progress["streak_days"] = 1
    progress["last_study_date"] = today


def check_achievements(progress):
    """Verifica y otorga logros."""
    achievements = progress.get("achievements", [])
    checks = [
        ("first_lesson", "🎓 Primera Lección", progress["total_exercises"] > 0),
        ("10_correct", "⭐ 10 Respuestas Correctas", progress["total_correct"] >= 10),
        ("50_correct", "🌟 50 Respuestas Correctas", progress["total_correct"] >= 50),
        ("100_correct", "💫 100 Respuestas Correctas", progress["total_correct"] >= 100),
        ("streak_3", "🔥 Racha de 3 días", progress["streak_days"] >= 3),
        ("streak_7", "🔥🔥 Racha de 7 días", progress["streak_days"] >= 7),
        ("streak_30", "🔥🔥🔥 Racha de 30 días", progress["streak_days"] >= 30),
        ("a1_complete", "🏅 Nivel A1 Completado", "A1" in [u.split(":")[0] for u in progress.get("completed_units", [])]),
        ("a2_complete", "🏅 Nivel A2 Completado", "A2" in [u.split(":")[0] for u in progress.get("completed_units", [])]),
        ("b1_complete", "🥈 Nivel B1 Completado", "B1" in [u.split(":")[0] for u in progress.get("completed_units", [])]),
        ("b2_complete", "🥈 Nivel B2 Completado", "B2" in [u.split(":")[0] for u in progress.get("completed_units", [])]),
        ("c1_complete", "🥇 Nivel C1 Completado", "C1" in [u.split(":")[0] for u in progress.get("completed_units", [])]),
    ]
    new_achievements = []
    for aid, name, condition in checks:
        if aid not in achievements and condition:
            achievements.append(aid)
            new_achievements.append(name)
    progress["achievements"] = achievements
    return new_achievements


# ─────────────────────────────────────────────────────────
# INTERFAZ DE USUARIO
# ─────────────────────────────────────────────────────────

def show_banner():
    """Muestra el banner de bienvenida."""
    clear_screen()
    banner = f"""
{colored('╔══════════════════════════════════════════════════════════════╗', Colors.CYAN)}
{colored('║', Colors.CYAN)}   🇬🇧  {colored('ENGLISH MASTER', Colors.BOLD + Colors.YELLOW)} - De Cero a Experto  🇬🇧              {colored('║', Colors.CYAN)}
{colored('║', Colors.CYAN)}                                                              {colored('║', Colors.CYAN)}
{colored('║', Colors.CYAN)}   Aprende inglés paso a paso con ejercicios interactivos     {colored('║', Colors.CYAN)}
{colored('║', Colors.CYAN)}   Niveles: A1 → A2 → B1 → B2 → C1 → C2                     {colored('║', Colors.CYAN)}
{colored('║', Colors.CYAN)}                                                    v{VERSION}   {colored('║', Colors.CYAN)}
{colored('╚══════════════════════════════════════════════════════════════╝', Colors.CYAN)}
"""
    print(banner)


def show_progress_bar(current, total, width=30, label=""):
    """Muestra una barra de progreso visual."""
    if total == 0:
        percentage = 0
    else:
        percentage = int((current / total) * 100)
    filled = int(width * current / total) if total > 0 else 0
    bar = '█' * filled + '░' * (width - filled)
    return f"{label} [{bar}] {percentage}%"


def show_dashboard(progress):
    """Muestra el panel de estado del estudiante."""
    clear_screen()
    level = progress["current_level"]
    level_data = COURSE_DATA[level]
    unit_idx = progress["current_unit"]
    total_units_in_level = len(level_data["units"])

    # Calcular progreso general
    all_levels = list(COURSE_DATA.keys())
    total_units_all = sum(len(COURSE_DATA[l]["units"]) for l in all_levels)
    completed = len(progress.get("completed_units", []))
    accuracy = 0
    if progress["total_exercises"] > 0:
        accuracy = int((progress["total_correct"] / progress["total_exercises"]) * 100)

    print(colored("┌─────────────────────────────────────────────────────────┐", Colors.CYAN))
    print(colored("│", Colors.CYAN) + colored("              📊 TU PROGRESO                            ", Colors.BOLD) + colored("│", Colors.CYAN))
    print(colored("├─────────────────────────────────────────────────────────┤", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  Nivel actual: {colored(level + ' - ' + level_data['name'], Colors.YELLOW)}" + " " * (40 - len(level) - len(level_data['name'])) + colored("│", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  Unidad: {unit_idx + 1}/{total_units_in_level}" + " " * 44 + colored("│", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  {show_progress_bar(completed, total_units_all, 25, 'General')}" + " " * 10 + colored("│", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  Precisión: {colored(str(accuracy) + '%', Colors.GREEN if accuracy >= 70 else Colors.RED)}" + " " * (43 - len(str(accuracy))) + colored("│", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  Ejercicios completados: {progress['total_exercises']}" + " " * (30 - len(str(progress['total_exercises']))) + colored("│", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  Racha: {colored('🔥 ' + str(progress['streak_days']) + ' días', Colors.YELLOW)}" + " " * (40 - len(str(progress['streak_days']))) + colored("│", Colors.CYAN))
    print(colored("│", Colors.CYAN) + f"  Sesiones: {progress['sessions_count']}" + " " * (44 - len(str(progress['sessions_count']))) + colored("│", Colors.CYAN))
    print(colored("└─────────────────────────────────────────────────────────┘", Colors.CYAN))


def show_menu(progress):
    """Muestra el menú principal."""
    show_dashboard(progress)
    level = progress["current_level"]
    unit_idx = progress["current_unit"]
    level_data = COURSE_DATA[level]

    if unit_idx < len(level_data["units"]):
        current_unit = level_data["units"][unit_idx]["title"]
    else:
        current_unit = "¡Nivel completado!"

    print(f"\n  Próxima lección: {colored(current_unit, Colors.GREEN)}")
    print(colored("\n  ¿Qué deseas hacer?\n", Colors.BOLD))
    print(f"  {colored('[1]', Colors.YELLOW)} 📖 Continuar con la siguiente lección")
    print(f"  {colored('[2]', Colors.YELLOW)} 📚 Ver vocabulario aprendido")
    print(f"  {colored('[3]', Colors.YELLOW)} 🏆 Ver logros")
    print(f"  {colored('[4]', Colors.YELLOW)} 🗺️  Seleccionar nivel/unidad")
    print(f"  {colored('[5]', Colors.YELLOW)} 📊 Estadísticas detalladas")
    print(f"  {colored('[6]', Colors.YELLOW)} 🔄 Repetir un ejercicio")
    print(f"  {colored('[0]', Colors.YELLOW)} 🚪 Salir (se guarda automáticamente)")

    choice = input(colored("\n  → Elige una opción: ", Colors.CYAN)).strip()
    return choice


def show_lesson(unit):
    """Muestra la lección teórica."""
    clear_screen()
    title = unit["title"]
    print(colored(f"{'='*60}", Colors.BLUE))
    print(colored(f"  📖 LECCIÓN: {title}", Colors.BOLD + Colors.BLUE))
    print(colored(f"{'='*60}", Colors.BLUE))
    print(unit["lesson"])
    pause()


def show_vocabulary(unit):
    """Muestra el vocabulario de la unidad."""
    clear_screen()
    print(colored(f"\n  📚 VOCABULARIO: {unit['title']}\n", Colors.BOLD + Colors.GREEN))
    print(colored(f"  {'Inglés':<30} {'Español':<25} {'Pronunciación'}", Colors.UNDERLINE))
    for eng, esp, pron in unit["vocabulary"]:
        print(f"  {colored(eng, Colors.YELLOW):<39} {esp:<25} /{pron}/")
    pause()


def run_exercises(unit, progress):
    """Ejecuta los ejercicios de una unidad."""
    clear_screen()
    exercises = unit["exercises"]
    random.shuffle(exercises)
    correct = 0
    total = len(exercises)

    print(colored(f"\n  ✏️  EJERCICIOS: {unit['title']}", Colors.BOLD + Colors.YELLOW))
    print(colored(f"  {total} preguntas | Necesitas {MIN_SCORE_TO_ADVANCE}% para avanzar\n", Colors.DIM))

    for i, ex in enumerate(exercises, 1):
        print(colored(f"\n  ─── Pregunta {i}/{total} ───", Colors.BLUE))

        if ex["type"] == "translate":
            print(f"\n  {ex['question']}")
            answer = input(colored("  Tu respuesta: ", Colors.CYAN)).strip().lower()
            if answer == ex["answer"].lower():
                print(colored("  ✅ ¡Correcto!", Colors.GREEN))
                correct += 1
            else:
                if answer == "":
                    print(colored(f"  💡 Pista: {ex['hint']}", Colors.YELLOW))
                    answer = input(colored("  Intenta de nuevo: ", Colors.CYAN)).strip().lower()
                    if answer == ex["answer"].lower():
                        print(colored("  ✅ ¡Correcto con pista!", Colors.GREEN))
                        correct += 1
                    else:
                        print(colored(f"  ❌ La respuesta correcta es: {colored(ex['answer'], Colors.YELLOW)}", Colors.RED))
                else:
                    print(colored(f"  ❌ La respuesta correcta es: {colored(ex['answer'], Colors.YELLOW)}", Colors.RED))

        elif ex["type"] == "multiple":
            print(f"\n  {ex['question']}\n")
            for j, opt in enumerate(ex["options"]):
                print(f"    {colored(str(j + 1), Colors.YELLOW)}) {opt}")
            try:
                answer = int(input(colored("\n  Tu respuesta (número): ", Colors.CYAN)).strip()) - 1
                if answer == ex["answer"]:
                    print(colored("  ✅ ¡Correcto!", Colors.GREEN))
                    correct += 1
                else:
                    correct_opt = ex["options"][ex["answer"]]
                    print(colored(f"  ❌ La respuesta correcta es: {colored(correct_opt, Colors.YELLOW)}", Colors.RED))
            except (ValueError, IndexError):
                correct_opt = ex["options"][ex["answer"]]
                print(colored(f"  ❌ Respuesta inválida. La correcta es: {colored(correct_opt, Colors.YELLOW)}", Colors.RED))

        elif ex["type"] == "fill":
            print(f"\n  {ex['question']}")
            answer = input(colored("  Completa: ", Colors.CYAN)).strip().lower()
            if answer == ex["answer"].lower():
                print(colored("  ✅ ¡Correcto!", Colors.GREEN))
                correct += 1
            else:
                if answer == "":
                    print(colored(f"  💡 Pista: {ex['hint']}", Colors.YELLOW))
                    answer = input(colored("  Intenta de nuevo: ", Colors.CYAN)).strip().lower()
                    if answer == ex["answer"].lower():
                        print(colored("  ✅ ¡Correcto con pista!", Colors.GREEN))
                        correct += 1
                    else:
                        print(colored(f"  ❌ La respuesta es: {colored(ex['answer'], Colors.YELLOW)}", Colors.RED))
                else:
                    print(colored(f"  ❌ La respuesta es: {colored(ex['answer'], Colors.YELLOW)}", Colors.RED))

        elif ex["type"] == "order":
            print(f"\n  {ex['question']}")
            answer = input(colored("  Tu respuesta: ", Colors.CYAN)).strip().lower()
            if answer == ex["answer"].lower():
                print(colored("  ✅ ¡Correcto!", Colors.GREEN))
                correct += 1
            else:
                print(colored(f"  ❌ El orden correcto es: {colored(ex['answer'], Colors.YELLOW)}", Colors.RED))

        # Auto-guardar después de cada ejercicio
        progress["total_exercises"] += 1
        if correct > (progress["total_correct"] + (i - correct)):
            pass
        save_progress(progress)

    # Resultados
    score = int((correct / total) * 100) if total > 0 else 0
    progress["total_correct"] += correct

    print(colored(f"\n  {'='*50}", Colors.BLUE))
    print(colored(f"\n  📊 RESULTADOS", Colors.BOLD))
    print(f"  Correctas: {colored(str(correct), Colors.GREEN)}/{total}")
    print(f"  Puntuación: {colored(str(score) + '%', Colors.GREEN if score >= MIN_SCORE_TO_ADVANCE else Colors.RED)}")

    if score >= MIN_SCORE_TO_ADVANCE:
        print(colored(f"\n  🎉 ¡Felicidades! Has aprobado esta unidad.", Colors.GREEN + Colors.BOLD))
    else:
        print(colored(f"\n  📝 Necesitas {MIN_SCORE_TO_ADVANCE}% para avanzar. ¡Sigue practicando!", Colors.YELLOW))

    # Guardar score de la unidad
    level = progress["current_level"]
    unit_idx = progress["current_unit"]
    unit_key = f"{level}:{unit_idx}"
    progress["unit_scores"][unit_key] = max(
        progress["unit_scores"].get(unit_key, 0), score
    )

    save_progress(progress)
    return score >= MIN_SCORE_TO_ADVANCE


def advance_unit(progress):
    """Avanza a la siguiente unidad o nivel."""
    level = progress["current_level"]
    unit_idx = progress["current_unit"]
    level_data = COURSE_DATA[level]

    unit_key = f"{level}:{unit_idx}"
    if unit_key not in progress["completed_units"]:
        progress["completed_units"].append(unit_key)

    # Add vocabulary to mastered list
    if unit_idx < len(level_data["units"]):
        for eng, esp, pron in level_data["units"][unit_idx]["vocabulary"]:
            if eng not in progress["vocabulary_mastered"]:
                progress["vocabulary_mastered"].append(eng)

    all_levels = list(COURSE_DATA.keys())
    current_level_idx = all_levels.index(level)

    if unit_idx + 1 < len(level_data["units"]):
        progress["current_unit"] = unit_idx + 1
    elif current_level_idx + 1 < len(all_levels):
        next_level = all_levels[current_level_idx + 1]
        progress["current_level"] = next_level
        progress["current_unit"] = 0
        print(colored(f"\n  🎊 ¡FELICIDADES! Has avanzado al nivel {next_level}!", Colors.GREEN + Colors.BOLD))
    else:
        print(colored("\n  🏆🏆🏆 ¡INCREÍBLE! ¡HAS COMPLETADO TODO EL CURSO! 🏆🏆🏆", Colors.YELLOW + Colors.BOLD))
        print(colored("  ¡Eres un EXPERTO en inglés! 🎓", Colors.GREEN))

    save_progress(progress)


def show_all_vocabulary(progress):
    """Muestra todo el vocabulario aprendido."""
    clear_screen()
    vocab = progress.get("vocabulary_mastered", [])
    if not vocab:
        print(colored("\n  📚 Aún no has aprendido vocabulario. ¡Comienza tu primera lección!", Colors.YELLOW))
    else:
        print(colored(f"\n  📚 VOCABULARIO APRENDIDO ({len(vocab)} palabras)\n", Colors.BOLD + Colors.GREEN))
        for i, word in enumerate(vocab, 1):
            print(f"  {i:>3}. {colored(word, Colors.YELLOW)}")
    pause()


def show_achievements(progress):
    """Muestra los logros obtenidos."""
    clear_screen()
    all_achievements = [
        ("first_lesson", "🎓 Primera Lección"),
        ("10_correct", "⭐ 10 Respuestas Correctas"),
        ("50_correct", "🌟 50 Respuestas Correctas"),
        ("100_correct", "💫 100 Respuestas Correctas"),
        ("streak_3", "🔥 Racha de 3 días"),
        ("streak_7", "🔥🔥 Racha de 7 días"),
        ("streak_30", "🔥🔥🔥 Racha de 30 días"),
        ("a1_complete", "🏅 Nivel A1 Completado"),
        ("a2_complete", "🏅 Nivel A2 Completado"),
        ("b1_complete", "🥈 Nivel B1 Completado"),
        ("b2_complete", "🥈 Nivel B2 Completado"),
        ("c1_complete", "🥇 Nivel C1 Completado"),
    ]
    earned = progress.get("achievements", [])
    print(colored("\n  🏆 LOGROS\n", Colors.BOLD + Colors.YELLOW))
    for aid, name in all_achievements:
        if aid in earned:
            print(f"  ✅ {colored(name, Colors.GREEN)}")
        else:
            print(f"  🔒 {colored(name, Colors.DIM)}")
    print(f"\n  Desbloqueados: {len(earned)}/{len(all_achievements)}")
    pause()


def show_stats(progress):
    """Muestra estadísticas detalladas."""
    clear_screen()
    print(colored("\n  📊 ESTADÍSTICAS DETALLADAS\n", Colors.BOLD + Colors.BLUE))
    accuracy = 0
    if progress["total_exercises"] > 0:
        accuracy = round((progress["total_correct"] / progress["total_exercises"]) * 100, 1)

    print(f"  Total de ejercicios: {progress['total_exercises']}")
    print(f"  Respuestas correctas: {progress['total_correct']}")
    print(f"  Precisión global: {accuracy}%")
    print(f"  Sesiones de estudio: {progress['sessions_count']}")
    print(f"  Racha actual: {progress['streak_days']} días")
    print(f"  Palabras aprendidas: {len(progress.get('vocabulary_mastered', []))}")
    print(f"  Unidades completadas: {len(progress.get('completed_units', []))}")

    print(colored("\n  Puntuaciones por unidad:", Colors.UNDERLINE))
    for unit_key, score in progress.get("unit_scores", {}).items():
        level, idx = unit_key.split(":")
        idx = int(idx)
        if level in COURSE_DATA and idx < len(COURSE_DATA[level]["units"]):
            unit_name = COURSE_DATA[level]["units"][idx]["title"]
            color = Colors.GREEN if score >= MIN_SCORE_TO_ADVANCE else Colors.RED
            print(f"  {level} - {unit_name}: {colored(str(score) + '%', color)}")
    pause()


def select_level_unit(progress):
    """Permite seleccionar un nivel y unidad específicos."""
    clear_screen()
    print(colored("\n  🗺️  SELECCIONAR NIVEL Y UNIDAD\n", Colors.BOLD + Colors.BLUE))
    all_levels = list(COURSE_DATA.keys())
    for i, level in enumerate(all_levels):
        data = COURSE_DATA[level]
        print(f"  {colored(str(i + 1), Colors.YELLOW)}) {level} - {data['name']}: {data['description']}")

    try:
        level_choice = int(input(colored("\n  Elige nivel (número): ", Colors.CYAN)).strip()) - 1
        if 0 <= level_choice < len(all_levels):
            chosen_level = all_levels[level_choice]
            units = COURSE_DATA[chosen_level]["units"]
            print()
            for j, unit in enumerate(units):
                status = "✅" if f"{chosen_level}:{j}" in progress.get("completed_units", []) else "📖"
                print(f"  {colored(str(j + 1), Colors.YELLOW)}) {status} {unit['title']}")

            unit_choice = int(input(colored("\n  Elige unidad (número): ", Colors.CYAN)).strip()) - 1
            if 0 <= unit_choice < len(units):
                progress["current_level"] = chosen_level
                progress["current_unit"] = unit_choice
                save_progress(progress)
                print(colored(f"\n  ✅ Cambiado a: {chosen_level} - {units[unit_choice]['title']}", Colors.GREEN))
            else:
                print(colored("  ❌ Unidad inválida.", Colors.RED))
        else:
            print(colored("  ❌ Nivel inválido.", Colors.RED))
    except (ValueError, IndexError):
        print(colored("  ❌ Opción inválida.", Colors.RED))
    pause()


# ─────────────────────────────────────────────────────────
# PROGRAMA PRINCIPAL
# ─────────────────────────────────────────────────────────

def main():
    show_banner()

    # Verificar si existe progreso guardado
    existing = load_progress()

    if existing:
        print(colored("  📁 Se encontró progreso guardado.", Colors.GREEN))
        level = existing["current_level"]
        unit = existing["current_unit"]
        level_name = COURSE_DATA[level]["name"]
        accuracy = 0
        if existing["total_exercises"] > 0:
            accuracy = int((existing["total_correct"] / existing["total_exercises"]) * 100)
        print(f"  Nivel: {colored(level + ' - ' + level_name, Colors.YELLOW)}")
        print(f"  Ejercicios completados: {existing['total_exercises']}")
        print(f"  Precisión: {accuracy}%")
        print(f"  Última sesión: {existing.get('last_session', 'N/A')[:10]}")

        print(colored("\n  ¿Qué deseas hacer?\n", Colors.BOLD))
        print(f"  {colored('[1]', Colors.YELLOW)} 📂 Cargar progreso guardado")
        print(f"  {colored('[2]', Colors.YELLOW)} 🆕 Empezar desde cero")
        print(f"  {colored('[3]', Colors.YELLOW)} 🚪 Salir")

        choice = input(colored("\n  → Elige una opción: ", Colors.CYAN)).strip()

        if choice == "1":
            progress = existing
            print(colored("\n  ✅ Progreso cargado exitosamente.", Colors.GREEN))
        elif choice == "2":
            confirm = input(colored("  ⚠️ ¿Estás seguro? Se perderá el progreso anterior (s/n): ", Colors.RED)).strip().lower()
            if confirm == 's':
                progress = create_new_progress()
                save_progress(progress)
                print(colored("\n  🆕 Nuevo progreso creado.", Colors.GREEN))
            else:
                progress = existing
                print(colored("\n  ✅ Progreso anterior conservado.", Colors.GREEN))
        elif choice == "3":
            print(colored("\n  👋 ¡Hasta pronto! Keep learning! 🇬🇧\n", Colors.CYAN))
            return
        else:
            progress = existing
    else:
        print(colored("  🆕 ¡Bienvenido! Empecemos desde cero.\n", Colors.GREEN))
        progress = create_new_progress()
        save_progress(progress)

    # Actualizar sesión y racha
    progress["sessions_count"] += 1
    check_streak(progress)
    save_progress(progress)

    time.sleep(1)

    # Loop principal
    while True:
        try:
            choice = show_menu(progress)

            if choice == "1":
                level = progress["current_level"]
                unit_idx = progress["current_unit"]
                level_data = COURSE_DATA[level]

                if unit_idx >= len(level_data["units"]):
                    # Check if there's a next level
                    all_levels = list(COURSE_DATA.keys())
                    current_idx = all_levels.index(level)
                    if current_idx + 1 < len(all_levels):
                        next_level = all_levels[current_idx + 1]
                        print(colored(f"\n  ¡Nivel {level} completado! Avanzando a {next_level}...", Colors.GREEN))
                        progress["current_level"] = next_level
                        progress["current_unit"] = 0
                        save_progress(progress)
                        continue
                    else:
                        print(colored("\n  🏆 ¡Has completado todo el curso! ¡Eres un experto!", Colors.YELLOW + Colors.BOLD))
                        pause()
                        continue

                unit = level_data["units"][unit_idx]

                # 1. Mostrar lección
                show_lesson(unit)

                # 2. Mostrar vocabulario
                show_vocabulary(unit)

                # 3. Ejecutar ejercicios
                passed = run_exercises(unit, progress)

                # Check achievements
                new_achievements = check_achievements(progress)
                if new_achievements:
                    print(colored("\n  🏆 ¡NUEVOS LOGROS DESBLOQUEADOS!", Colors.YELLOW + Colors.BOLD))
                    for a in new_achievements:
                        print(colored(f"  → {a}", Colors.GREEN))

                # 4. Avanzar si aprobó
                if passed:
                    advance_unit(progress)
                else:
                    print(colored("\n  💪 No te desanimes. Puedes repetir la lección.", Colors.YELLOW))

                save_progress(progress)
                pause()

            elif choice == "2":
                show_all_vocabulary(progress)

            elif choice == "3":
                show_achievements(progress)

            elif choice == "4":
                select_level_unit(progress)

            elif choice == "5":
                show_stats(progress)

            elif choice == "6":
                # Repetir ejercicio actual
                level = progress["current_level"]
                unit_idx = progress["current_unit"]
                level_data = COURSE_DATA[level]
                if unit_idx < len(level_data["units"]):
                    unit = level_data["units"][unit_idx]
                    run_exercises(unit, progress)
                    save_progress(progress)
                    pause()
                else:
                    print(colored("  No hay ejercicios pendientes en esta unidad.", Colors.YELLOW))
                    pause()

            elif choice == "0":
                save_progress(progress)
                print(colored("\n  💾 Progreso guardado automáticamente.", Colors.GREEN))
                print(colored("  👋 ¡Hasta la próxima! Keep learning English! 🇬🇧\n", Colors.CYAN))
                break

            else:
                print(colored("  ❌ Opción no válida.", Colors.RED))
                time.sleep(1)

        except KeyboardInterrupt:
            save_progress(progress)
            print(colored("\n\n  💾 Progreso guardado. ¡Hasta pronto! 👋\n", Colors.GREEN))
            break


if __name__ == "__main__":
    main()
