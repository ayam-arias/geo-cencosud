# Cencosud 3D · Red de tiendas + Juego "Canasta Saludable"

![GeoIAN](https://img.shields.io/badge/GeoIAN-An%C3%A1lisis%20Geoespacial-21A9D8) ![Datos](https://img.shields.io/badge/datos-OpenStreetMap%20(ODbL)-E8772A) ![Estado](https://img.shields.io/badge/estado-MVP-1B2A4A)

Prototipo (MVP) con dos piezas:

1. **Mapa 3D de la red** (`index.html`): tiendas Jumbo, Santa Isabel, Paris, Easy, Spid y centros comerciales de Cencosud en Chile, con maquetas 3D por formato.
2. **Juego educativo 3D** (`juego.html`): un niño o una niña recorre los pasillos de un supermercado con su carro, junta monedas y arma una canasta saludable.

**Demo:** https://ayam-arias.github.io/geo-cencosud/ · **Juego:** https://ayam-arias.github.io/geo-cencosud/juego.html

## Novedades v2
- **Atlas por región:** 16 regiones de norte a sur con ficha regional (tiendas por marca, superficie, densidad por 10 mil km², distancia típica a la tienda más cercana y comunas principales), resaltado y oscurecimiento del resto del país.
- **Globo terráqueo:** abre con el planeta en imagen satelital y se acerca a Chile en vista cenital; se gira arrastrando, con zoom libre, y se puede cambiar a mapa plano.
- **Relieve como Chile 3D:** mapa base oscuro, satelital, relieve sombreado o topográfico; sombreado del DEM; exageración vertical ajustable de 0 a 4×; giro automático, vista en planta y captura PNG.
- **Ficha de tienda:** dirección, horario OSM, tienda más cercana de la misma marca y de otra marca, red Cencosud a ≤ 3 km, maqueta 3D y enlace a OpenStreetMap.
- **Cuentas en el juego (como Topoblox):** apodo + PIN, partida guardada en la nube (personaje, tienda, niveles, récords, insignias), puntajes y ranking semanal e histórico en Supabase. También se puede jugar como invitado.
- **Tienda jugable:** Jumbo, Santa Isabel o Spid (Spid siempre con reloj).
- **Logos de marca:** simbología del mapa, fichas, leyenda y juego con los logos de Cencosud, Jumbo, Santa Isabel, Spid, Paris, Easy y Puntos Cencosud (`assets/logos/`). Ícono de pestaña con el logo de Cencosud.
- **Música ambiental en el juego:** lounge de supermercado original generado en el navegador con Web Audio (piano eléctrico, bajo, escobillas y campanita de aviso); se activa o silencia con 🎵 o la tecla M.

## Novedades v3 · Ecosistema Cencosud en el juego
- **Marca propia Cencosud:** punta de góndola *Cuisine & Co* (+3 por producto).
- **Productos nacionales:** +5 por producto chileno y una **Feria de productores nacionales** interactiva (+4 por productor local), con el porcentaje nacional de la canasta en los resultados.
- **Colaboración simulada con Guallarauco** (marca chilena de jugos y fruta): stand propio con bonificación de +6. Es una simulación de demostración, sin acuerdo con la marca.
- **Ruta CencoPay:** recorrido guiado por un anillo y una flecha celestes (stand de colaboración → Cuisine & Co → feria → pago con CencoPay). Completarlo da +15 puntos y la insignia "Ruta CencoPay".
- **Pago y Puntos Cencosud (simulados):** al pagar se elige CencoPay (×2 Puntos Cencosud) u otro medio (×1); cada 10 puntos del juego equivalen a 1 Punto Cencosud.
- **Canje:** cupones que se aplican en la próxima partida (−1 moneda en frutas y verduras o en Cuisine & Co, +3 monedas) y beneficios simulados del ecosistema (Spid, Paris, Easy, Cenco Malls). Saldo y billetera se guardan en la cuenta.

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

## Base de datos del juego (Supabase)
Tablas `cs_jugadores`, `cs_sesiones`, `cs_partidas` y `cs_puntajes` con RLS activo y sin acceso directo: el navegador solo llama funciones RPC (`cs_registrar`, `cs_ingresar`, `cs_salir`, `cs_cargar_partida`, `cs_guardar_partida`, `cs_registrar_puntaje`, `cs_ranking`). El PIN se guarda con hash bcrypt (pgcrypto), hay bloqueo de 10 minutos tras 5 intentos fallidos, sesiones de 60 días, puntaje limitado a 0–1000 y un mínimo de 20 s entre registros. La clave publicable del frontend no da acceso a las tablas.

## Datos y actualización
Pipeline `scripts/pipeline.py` → consulta Overpass API (OpenStreetMap) → clasifica por marca → asigna región por punto en polígono (`data/regiones.geojson`) → escribe `data/tiendas.json`. GitHub Actions (`.github/workflows/update.yml`) lo ejecuta cada lunes y con `workflow_dispatch`, y solo hace commit si hay cambios.

Cascada de datos en el navegador: `data/tiendas.json` → Overpass en vivo → demo etiquetada (`data/demo.json`, ubicaciones aproximadas).

## Stack
MapLibre GL JS 5 (proyección globo) · Chart.js 4 · Three.js r128 · Supabase (PostgreSQL + RPC) · Python (requests, shapely) · GitHub Actions · GitHub Pages.

## Fuentes y referencias
- Apple App Store. (s. f.). *CencoPay, tu billetera digital* [Aplicación móvil]. https://apps.apple.com/us/app/-/id6443818348
- Jumbo. (s. f.). *Guallarauco* [Catálogo en línea]. https://www.jumbo.cl/guallarauco
- Wikipedia. (s. f.). *Jumbo (hypermarket)*. https://en.wikipedia.org/wiki/Jumbo_Hypermarkets
- Biblioteca del Congreso Nacional de Chile. (2012). *Ley 20.606 sobre composición nutricional de los alimentos y su publicidad*. https://www.bcn.cl/leychile/navegar?idNorma=1041570
- Biblioteca del Congreso Nacional de Chile. (2013). *Ley 20.670 que crea el Sistema Elige Vivir Sano*. https://www.bcn.cl/leychile/navegar?idNorma=1051410
- Ministerio de Salud. (2022). *Guías alimentarias para Chile*. Gobierno de Chile.
- OpenStreetMap contributors. (2026). *OpenStreetMap* [Base de datos]. https://www.openstreetmap.org
- Cortés, F. (s. f.). *Chile-GeoJSON* [Repositorio]. GitHub. https://github.com/fcortes/Chile-GeoJSON

## Créditos y descargos
Prototipo independiente con fines demostrativos; las marcas y logos pertenecen a sus titulares y se usan solo para presentar el prototipo a Cencosud. El personaje guía "Palti" y los personajes del juego son diseños originales.

## Autor
**Ian Arias · Análisis Geoespacial (GeoIAN)** — [GitHub](https://github.com/ayam-arias) · [LinkedIn](https://www.linkedin.com/in/ian-arias/) · [Portafolio](https://ayam-arias.github.io)

Topics sugeridos: `geoian` `geospatial` `chile` `retail` `maplibre` `threejs` `serious-game` `openstreetmap`

## Uso de IA

Parte del código y de los textos se desarrolló con asistencia de Claude (Anthropic). El autor es responsable del contenido.

## Cómo citar

Arias-Carrasco, I. (2026). *Cencosud 3D: red de tiendas y juego Canasta Saludable* [Software]. GitHub. https://github.com/ayam-arias/geo-cencosud

GitHub también entrega la cita en APA y BibTeX con el botón "Cite this repository".
