from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="english-master",
    version="1.0.0",
    author="Tu Nombre",
    author_email="tu-email@ejemplo.com",
    description="Aprende inglés desde cero hasta experto - Curso interactivo en terminal",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/TU-USUARIO/english-master",
    packages=find_packages(),
    py_modules=["english_learner"],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "english-master=english_learner:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Natural Language :: Spanish",
        "Topic :: Education",
    ],
    keywords="english learning education idiomas ingles aprender",
)
