import random

# ══════════════════════════════════════════════════════
#  TP6 — Gestión de Álbum de Figuritas (POO)
#  Laboratorio de Aplicaciones II - 6° G - 2026
#  Archivo: logica_album.py  →  clases del sistema
# ══════════════════════════════════════════════════════

# Base de datos de jugadores reales de la Selección Argentina
JUGADORES = [
    (1,  "Lionel Messi",        "Inter Miami"),
    (2,  "Emiliano Martínez",   "Aston Villa"),
    (3,  "Nicolás Otamendi",    "Benfica"),
    (4,  "Cristian Romero",     "Tottenham"),
    (5,  "Nicolás Tagliafico",  "Olympique Lyon"),
    (6,  "Nahuel Molina",       "Atletico Madrid"),
    (7,  "Gonzalo Montiel",     "Nottingham Forest"),
    (8,  "Rodrigo De Paul",     "Inter Miami"),
    (9,  "Leandro Paredes",     "Boca Juniors"),
    (10, "Enzo Fernández",      "Chelsea"),
    (11, "Alexis Mac Allister", "Liverpool"),
    (12, "Exequiel Palacios",   "Bayer Leverkusen"),
    (13, "Giovanni Lo Celso",   "Villarreal"),
    (14, "Julián Álvarez",      "Atletico Madrid"),
    (15, "Lautaro Martínez",    "Inter Milan"),
    (16, "Nicolás González",    "Atletico Madrid"),
    (17, "Thiago Almada",       "Lyon"),
    (18, "Lisandro Martínez",   "Manchester United"),
    (19, "Leonardo Balerdi",    "Marseille"),
    (20, "Nahuel Guz",          "San Lorenzo"),
    (21, "Giuliano Simeone",    "Atletico Madrid"),
    (22, "Franco Mastantuono",  "Real Madrid"),
    (23, "Nicolás Paz",         "Como"),
    (24, "Germán Pezzella",     "Real Betis"),
    (25, "Walter Kannemann",    "Grêmio"),
]

TOTAL_FIGURITAS = len(JUGADORES)


# ──────────────────────────────────────────────────────
#  CLASE 1: Figurita
#  Atributos: id, nombre_jugador, equipo
# ──────────────────────────────────────────────────────
class Figurita:

    def __init__(self, id, jugador, equipo):
        self.id      = id
        self.jugador = jugador
        self.equipo  = equipo

    def __str__(self):
        return f"#{self.id:02d} | {self.jugador:<25} | {self.equipo}"


# ──────────────────────────────────────────────────────
#  CLASE 2: Sobre
#  Atributos: contenido (lista de Figuritas)
#  Método:    generar_figuritas() — crea 5 objetos Figurita al azar
# ──────────────────────────────────────────────────────
class Sobre:

    CANTIDAD_POR_SOBRE = 5

    def __init__(self):
        self.contenido = []
        self.generar_figuritas()

    def generar_figuritas(self):
        """Genera 5 figuritas aleatorias sin repetir dentro del mismo sobre."""
        seleccion = random.sample(JUGADORES, self.CANTIDAD_POR_SOBRE)
        for id_fig, jugador, equipo in seleccion:
            self.contenido.append(Figurita(id_fig, jugador, equipo))

    def mostrar_contenido(self):
        """Muestra las figuritas que contiene el sobre."""
        for fig in self.contenido:
            print(f"   🃏 {fig}")


# ──────────────────────────────────────────────────────
#  CLASE 3: Album
#  Atributos: propietario, figuritas_pegadas (lista)
#  Métodos:   pegar_figurita(), contar_faltantes(), mostrar_estado()
# ──────────────────────────────────────────────────────
class Album:

    def __init__(self, propietario):
        self.propietario       = propietario
        self.figuritas_pegadas = []   # lista de objetos Figurita

    # ── Pegar una figurita (evita duplicados) ──
    def pegar_figurita(self, fig):
        """
        Intenta pegar una figurita en el álbum.
        Retorna True si se pegó, False si ya estaba (duplicada).
        """
        if any(f.id == fig.id for f in self.figuritas_pegadas):
            return False
        self.figuritas_pegadas.append(fig)
        return True

    # ── Contar cuántas faltan ──
    def contar_faltantes(self):
        """Devuelve la cantidad de figuritas que faltan para completar el álbum."""
        return TOTAL_FIGURITAS - len(self.figuritas_pegadas)

    # ── Porcentaje de completado ──
    def porcentaje(self):
        return (len(self.figuritas_pegadas) / TOTAL_FIGURITAS) * 100

    # ── Mostrar estado completo del álbum ──
    def mostrar_estado(self):
        """Muestra todas las figuritas pegadas y el progreso."""
        pegadas = len(self.figuritas_pegadas)
        print(f"\n   📖 Álbum de: {self.propietario}")
        print(f"   Progreso: {pegadas}/{TOTAL_FIGURITAS} figuritas  ({self.porcentaje():.1f}%)")
        print("   " + "─" * 50)

        if not self.figuritas_pegadas:
            print("   ¡El álbum está vacío! Abrí un sobre para empezar.")
            return

        # Ordenar por id para mostrar en orden
        ordenadas = sorted(self.figuritas_pegadas, key=lambda f: f.id)
        for fig in ordenadas:
            print(f"   ✅ {fig}")

    # ── Mostrar figuritas que faltan ──
    def mostrar_faltantes(self):
        """Muestra las figuritas que todavía no están en el álbum."""
        ids_pegados = {f.id for f in self.figuritas_pegadas}
        faltantes   = [j for j in JUGADORES if j[0] not in ids_pegados]

        print(f"\n   ❌ Faltan {self.contar_faltantes()} figuritas para completar el álbum:")
        print("   " + "─" * 50)

        if not faltantes:
            print("   ¡No falta ninguna! ¡Álbum completo! 🏆")
            return

        for id_fig, jugador, equipo in faltantes:
            print(f"   ❌ #{id_fig:02d} | {jugador:<25} | {equipo}")
