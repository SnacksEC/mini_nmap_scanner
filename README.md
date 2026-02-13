# Mini Nmap Scanner en Python

Un laboratorio de escaneo de puertos y servicios desarrollado en Python utilizando la librería `python-nmap`.  
Permite detectar puertos abiertos, servicios, versiones y ejecutar scripts de Nmap de manera sencilla.

---

## Características

- Escaneo de host y puertos
- Detección de servicios y versiones (`-sV`)
- Escaneo con scripts de Nmap (`-sC`)
- Manejo de errores cuando un host no responde
- Resultados exportables a archivo de texto

---

## Instalación

1. Clonar el repositorio:

git clone https://github.com/SnacksEC/mini_nmap_scanner.git

2. Entrar a la carpeta del proyecto:

cd mini_nmap_scanner

3. Crear entorno virtual (opcional pero recomendado):

python3 -m venv scanner_env
source scanner_env/bin/activate

4. Instalar dependencias:

pip install -r requirements.txt

---

## Uso

1. ejecutar script:

python3 scan.py

2. Ingresar la IP objetivo cuando el script lo solicite.

3. Revisar los puertos detectados y seleccionar si quieres usar los scripts de Nmap.

4. Los resultados se mostrarán en la terminal y se pueden guardar en un archivo de texto si lo deseas.

