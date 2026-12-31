"""31 dic 2026: último repaso de Año Nuevo en la guía de Navidad (Gonza y Ana).
Horarios de los parques del 31, Animal Kingdom cierra a las 20, Magic Kingdom sin entradas de un día,
noche seca y fresca, llegar a Universal antes de las 21. Fecha de actualización al día."""
import pathlib, re
f = pathlib.Path(__file__).resolve().parent.parent / "web/blog/navidad-disney-world/index.html"
s = f.read_text(encoding="utf-8")
R = [
 ("<td>Cierra a la tarde y no tiene fuegos</td>", "<td>Cierra a las 8 p. m. y no tiene fuegos</td>"),
 ("Animal Kingdom cierra a la tarde.", "Animal Kingdom cierra a las 8 p. m."),
 ("</tbody></table><p>Nuestras recomendaciones para esa noche:</p>",
  "</tbody></table>"
  "<p><strong>Horarios del 31:</strong> Magic Kingdom abre de 8 de la mañana a 1 de la madrugada; EPCOT, de 9 a 1; Hollywood Studios, de 9 a medianoche, y Animal Kingdom, de 8 de la mañana a 8 de la noche. En Universal, Universal Studios e Islands of Adventure van de 9 a 1, y Epic Universe, de 10 a medianoche. En Magic Kingdom hay además desfile a las 8:15 p. m.</p>"
  "<p><strong>Magic Kingdom ya no vende entradas de un día para el 31, ni con Park Hopper.</strong> Quien tiene pase anual o Park Hopper puede intentar entrar más tarde, pero solo si queda lugar. Para los otros parques, la web oficial muestra si todavía hay entradas. Para esta noche se espera tiempo seco y fresco, de unos 10 a 12 grados a la medianoche: lleven abrigo para los chicos.</p>"
  "<p>Nuestras recomendaciones para esa noche:</p>"),
 ("En Universal, el estacionamiento puede llenarse temprano esa noche.",
  "En Universal, el estacionamiento puede llenarse temprano esa noche: Universal recomienda llegar antes de las 9 p. m."),
 ('<p class="meta">Actualizado el 24 de diciembre de 2026</p>', '<p class="meta">Actualizado el 31 de diciembre de 2026</p>'),
]
for a, b in R:
    n = s.count(a); assert n >= 1, a
    s = s.replace(a, b)
s = re.sub(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-12-31"', s)
f.write_text(s, encoding="utf-8"); print("ok")
f2 = f.parent.parent / "mejores-atracciones-animal-kingdom/index.html"; t = f2.read_text(encoding="utf-8").replace("Animal Kingdom cierra a la tarde y no tiene fuegos", "Animal Kingdom cierra a las 8 p. m. y no tiene fuegos"); f2.write_text(t, encoding="utf-8")
