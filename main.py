# ══════════════════════════════════════════════════════
#  TP6 — Gestión de Álbum de Figuritas (POO)
#  Laboratorio de Aplicaciones II - 6° G - 2026
#  Archivo: main.py  →  menú e interacción con el usuario
# ══════════════════════════════════════════════════════

from logica_album import Album, Sobre, TOTAL_FIGURITAS


# ── Separador visual ──
def separador(titulo=""):
    linea = "═" * 52
    if titulo:
        print(f"\n╔{linea}╗")
        print(f"║  {titulo:<50}║")
        print(f"╚{linea}╝")
    else:
        print(f"  {'─' * 50}")


# ── Barra de progreso visual ──
def barra_progreso(pegadas, total, ancho=30):
    llenas   = int((pegadas / total) * ancho)
    vacias   = ancho - llenas
    pct      = (pegadas / total) * 100
    barra    = "█" * llenas + "░" * vacias
    return f"[{barra}] {pct:.1f}%  ({pegadas}/{total})"


# ── Mostrar menú principal ──
def mostrar_menu(album, sobre_actual):
    separador("MI ÁLBUM DE FIGURITAS  ⭐  Argentina 2026")
    print(f"  👤 Coleccionista : {album.propietario}")
    print(f"  📊 Progreso      : {barra_progreso(len(album.figuritas_pegadas), TOTAL_FIGURITAS)}")
    tiene_sobre = "Sí ✅" if sobre_actual else "No ❌"
    print(f"  📦 Sobre abierto : {tiene_sobre}")
    separador()
    print("  1. Abrir un sobre")
    print("  2. Pegar figuritas del sobre al álbum")
    print("  3. Ver estado del álbum")
    print("  4. Ver figuritas que faltan")
    print("  5. Salir")
    separador()


def main():

    # ── Pedir nombre del coleccionista ──
    separador("BIENVENIDO AL ÁLBUM DE FIGURITAS")
    nombre = input("  ¿Cuál es tu nombre? ").strip()
    if not nombre:
        nombre = "Coleccionista"

    mi_album    = Album(nombre)
    sobre_actual = None

    print(f"\n  ¡Hola, {nombre}! Empezá tu colección. 🎉")

    # ══════════════════════════════════════
    #  LOOP PRINCIPAL DEL MENÚ
    # ══════════════════════════════════════
    while True:

        mostrar_menu(mi_album, sobre_actual)
        op = input("  Elegí una opción (1-5): ").strip()

        # ──────────────────────────────────
        #  OPCIÓN 1: Abrir un sobre
        # ──────────────────────────────────
        if op == "1":
            separador("ABRIENDO SOBRE...")
            sobre_actual = Sobre()
            print(f"\n  ¡Abriste un sobre! Contiene {len(sobre_actual.contenido)} figuritas:\n")
            sobre_actual.mostrar_contenido()

            if sobre_actual:
                print("\n  💡 Usá la opción 2 para pegarlas en tu álbum.")

        # ──────────────────────────────────
        #  OPCIÓN 2: Pegar figuritas del sobre
        # ──────────────────────────────────
        elif op == "2":
            separador("PEGANDO FIGURITAS")

            if not sobre_actual:
                print("\n  ⚠️  No tenés ningún sobre abierto.")
                print("     Primero usá la opción 1 para abrir uno.")
            else:
                pegadas_ahora  = 0
                duplicadas     = 0

                print()
                for fig in sobre_actual.contenido:
                    if mi_album.pegar_figurita(fig):
                        print(f"  ✅ ¡Pegaste a {fig.jugador}! ({fig.equipo})")
                        pegadas_ahora += 1
                    else:
                        print(f"  🔁 {fig.jugador} ya estaba en el álbum. (duplicada)")
                        duplicadas += 1

                print()
                separador()
                print(f"  Resultado: {pegadas_ahora} pegada(s) nuevas · {duplicadas} duplicada(s)")
                print(f"  {barra_progreso(len(mi_album.figuritas_pegadas), TOTAL_FIGURITAS)}")

                # Detectar álbum completo
                if mi_album.contar_faltantes() == 0:
                    print("\n  🏆 ¡¡ÁLBUM COMPLETO!! ¡Felicitaciones, " + nombre + "! 🎉")

                sobre_actual = None   # el sobre queda vacío después de pegar

        # ──────────────────────────────────
        #  OPCIÓN 3: Ver estado del álbum
        # ──────────────────────────────────
        elif op == "3":
            separador("ESTADO DEL ÁLBUM")
            mi_album.mostrar_estado()

        # ──────────────────────────────────
        #  OPCIÓN 4: Ver cuántas faltan
        # ──────────────────────────────────
        elif op == "4":
            separador("FIGURITAS FALTANTES")
            mi_album.mostrar_faltantes()
            print()
            faltantes = mi_album.contar_faltantes()
            if faltantes > 0:
                print(f"  📌 Te faltan {faltantes} figuritas para completar el álbum al 100%.")
            else:
                print("  🏆 ¡Álbum al 100%! ¡Lo completaste!")

        # ──────────────────────────────────
        #  OPCIÓN 5: Salir
        # ──────────────────────────────────
        elif op == "5":
            separador("HASTA LA PRÓXIMA")
            print(f"\n  Chau, {nombre}! Guardaste {len(mi_album.figuritas_pegadas)} figuritas.")
            print(f"  Progreso final: {barra_progreso(len(mi_album.figuritas_pegadas), TOTAL_FIGURITAS)}\n")
            break

        # ──────────────────────────────────
        #  Opción inválida
        # ──────────────────────────────────
        else:
            print("\n  ⚠️  Opción inválida. Ingresá un número del 1 al 5.")

        input("\n  Presioná Enter para continuar...")


# ── Punto de entrada ──
if __name__ == "__main__":
    main()
