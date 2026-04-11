# IF salygos
# Parasykite programas naudodami salygos sakini IF nenaudojant jokiu ciklu ir masyvu.
# 1. Duotos 3 staciakampiu krastines. Parasyti programa kuri atspausdintu vidutinio plota.

# 3 staciakampiu krastines (belekokie duomenys)
ilgis1 = 5
plotis1 = 3
ilgis2 = 4
plotis2 = 6
ilgis3 = 7
plotis3 = 2

plotas1 = ilgis1 * plotis1 # skaiciuojam plota kiekvieno po viena
plotas2 = ilgis2 * plotis2
plotas3 = ilgis3 * plotis3
# skaiciuojam vidutini ju visu 3 plota
vidPlotasVisu = (plotas1 + plotas2 + plotas3) / 3

print(f"vidutinis plotas yra {vidPlotasVisu}")