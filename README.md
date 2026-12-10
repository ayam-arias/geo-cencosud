# Cencosud 3D · Red de tiendas + Juego "Canasta Saludable"

![GeoIAN](https://img.shields.io/badge/GeoIAN-An%C3%A1lisis%20Geoespacial-22d3ee) ![Datos](https://img.shields.io/badge/datos-OpenStreetMap%20(ODbL)-ff8a1f) ![Estado](https://img.shields.io/badge/estado-MVP-4aa3e8)

Prototipo (MVP) con dos piezas:

1. **Mapa 3D de la red** (`index.html`): tiendas Jumbo, Santa Isabel, Paris, Easy, Spid y centros comerciales de Cencosud en Chile, con maquetas 3D por formato.
2. **Juego educativo 3D** (`juego.html`): un niño o una niña recorre los pasillos de un supermercado con su carro, junta monedas y arma una canasta saludable.

**Demo:** https://ayam-arias.github.io/geo-cencosud/ · **Juego:** https://ayam-arias.github.io/geo-cencosud/juego.html

## Mapa 3D · funciones
- Mapa oscuro o satelital con relieve (DEM), maquetas 3D esquemáticas por formato (hipermercado, supermercado, tienda por departamento, mejoramiento del hogar, centro comercial, tienda rápida).
- Filtro por marca, buscador por nombre, comuna o región, y lista con vuelo 3D a cada tienda.
- Indicadores (tiendas, regiones, comunas), gráfico apilado por región de norte a sur y gráfico de distribución por marca.
- Capa de densidad (mapa de calor) y coroplético regional.
- **Análisis de cobertura:** clic en el mapa con radio de 1 a 30 km; muestra las tiendas dentro del radio y la más cercana de cada marca, con distancia geodésica (haversine).
- Recorrido automático por los centros comerciales y exportación a CSV o GeoJSON.

## Juego "Canasta Saludable 3D" · mecánica
| Nivel | Misión | Presupuesto | Reglas extra |
|---|---|---|---|
| 1 · Explorador | Fruta, verdura y lácteo | 5 🪙 + 8 en el piso | Sin tiempo |
| 2 · Chef saludable | + cereal y proteína | 4 🪙 + 9 en el piso | 180 s |
| 3 · Súper experto | + agua o bebida sin sellos | 3 🪙 + 9 en el piso | 150 s y alergia alimentaria al azar (leche, gluten, huevo o maní) |

Puntaje: sin sellos +10; cada sello "ALTO EN" −5; producto nacional +3; grupo de la misión +10; alérgeno −25; bonos por canasta completa, ahorro y tiempo. Ranking local en el navegador. Controles: teclado (flechas/WASD + E) y botones táctiles en el celular.

Los precios y sellos del juego son **ilustrativos** y no representan productos reales.

## Datos y actualización
Pipeline `scripts/pipeline.py` → consulta Overpass API (OpenStreetMap) → clasifica por marca → asigna región por punto en polígono (`data/regiones.geojson`) → escribe `data/tiendas.json`. GitHub Actions (`.github/workflows/update.yml`) lo ejecuta cada lunes y con `workflow_dispatch`, y solo hace commit si hay cambios.

Cascada de datos en el navegador: `data/tiendas.json` → Overpass en vivo → demo etiquetada (`data/demo.json`, ubicaciones aproximadas).

## Stack
MapLibre GL JS 4.7 · Chart.js 4 · Three.js r128 · Python (requests, shapely) · GitHub Actions · GitHub Pages.

## Fuentes y referencias
- Biblioteca del Congreso Nacional de Chile. (2012). *Ley 20.606 sobre composición nutricional de los alimentos y su publicidad*. https://www.bcn.cl/leychile/navegar?idNorma=1041570
- Biblioteca del Congreso Nacional de Chile. (2013). *Ley 20.670 que crea el Sistema Elige Vivir Sano*. https://www.bcn.cl/leychile/navegar?idNorma=1051410
- Ministerio de Salud. (2022). *Guías alimentarias para Chile*. Gobierno de Chile.
- OpenStreetMap contributors. (2026). *OpenStreetMap* [Base de datos]. https://www.openstreetmap.org
- Cortés, F. (s. f.). *Chile-GeoJSON* [Repositorio]. GitHub. https://github.com/fcortes/Chile-GeoJSON

## Créditos y descargos
Prototipo independiente con fines demostrativos; las marcas pertenecen a sus titulares, sin vínculo oficial con Cencosud. El personaje guía "Palti" y los personajes del juego son diseños originales. Paleta inspirada en fach.mil.cl; sitio personal sin vínculo oficial con la FACH.

## Autor
**Ian Arias · Análisis Geoespacial (GeoIAN)** — [GitHub](https://github.com/ayam-arias) · [LinkedIn](https://www.linkedin.com/in/ian-arias-carrasco/) · [Portafolio](https://ayam-arias.github.io)

Topics sugeridos: `geoian` `geospatial` `chile` `retail` `maplibre` `threejs` `serious-game` `openstreetmap`
