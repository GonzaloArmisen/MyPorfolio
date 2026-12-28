# Instalación
1. Guardá una copia de tu repositorio actual.
2. Subí todo este contenido a la raíz (incluidas las carpetas ocultas .github y el archivo .pages.yml). Conservá Trabajos/ y Logos/. El index.html viejo ya no se usa.
3. GitHub > Settings > Pages > Source: "GitHub Actions". Si tu rama no es main, cambiala en .github/workflows/deploy.yml.
4. Entrá a https://app.pagescms.org con GitHub y abrí el repositorio para editar proyectos.
Probar en tu computadora: python3 build.py && python3 -m http.server -d dist
Los textos de About (incluye Experience y Skills) y Contact están en content/pages/.
