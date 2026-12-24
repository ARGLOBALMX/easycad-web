#!/usr/bin/env python3
"""Builds the help center (help/) from the articles below. Run from the site's folder: python3 tools/build-help.py
Text goes in pairs (English, Spanish). Small marks: [[X]] = key or button, {{cmd}} = the Command or Ctrl key."""
import html, json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "help"
MAIL = "arglobal3000@gmail.com"

def p(en, es): return ("p", en, es)
def h(en, es): return ("h", en, es)
def ol(*items): return ("ol", items)
def ul(*items): return ("ul", items)
def tip(en, es): return ("tip", en, es)
def pic(name, w, hgt, en, es): return ("pic", name, w, hgt, en, es)
def table(*rows): return ("table", rows)

# (slug, title en, title es, summary en, summary es, blocks)
SECTIONS = [
("start", "Getting started", "Primeros pasos", [
 ("quick-look", "A quick look at Easy-Cad", "Un vistazo rápido a Easy-Cad", "The window, part by part, and the guide to download.", "La ventana, parte por parte, y la guía para descargar.", [
  pic("window", 1224, 1110, "The Easy-Cad window with notes pointing to its main parts", "La ventana de Easy-Cad con notas que señalan sus partes principales"),
  ul(("<b>Top:</b> the drawing tools, [[Elements]], undo, print and units.", "<b>Arriba:</b> las herramientas de dibujo, [[Elementos]], deshacer, imprimir y unidades."),
     ("<b>Left:</b> what helps you draw (Grid, Snap, Ortho, Guides) and what you see (Lengths, Angles, Areas, Notes).", "<b>Izquierda:</b> lo que te ayuda a dibujar (Cuadrícula, Snap, Ortho, Guías) y lo que se ve (Medidas, Ángulos, Áreas, Notas)."),
     ("<b>Right:</b> the Info panel, with totals and the exact values of what you select.", "<b>Derecha:</b> el panel Info, con los totales y los valores exactos de lo que selecciones."),
     ("<b>Bottom:</b> the total length and area of the drawing.", "<b>Abajo:</b> la longitud y el área totales del dibujo.")),
  p('Prefer to print it? <a href="/help/easy-cad-getting-started.pdf">Download the 6-page guide (PDF)</a>.', '¿Prefieres imprimirla? <a href="/help/easy-cad-primeros-pasos.pdf">Descarga la guía de 6 páginas (PDF)</a>.'),
 ]),
 ("first-room", "Draw your first room", "Dibuja tu primer cuarto", "A 4 × 3 metre room in five steps.", "Un cuarto de 4 × 3 metros en cinco pasos.", [
  pic("room", 640, 624, "A 4 by 3 metre room with its 12 square metre area", "Un cuarto de 4 por 3 metros con su área de 12 metros cuadrados"),
  ol(("Check that the unit at the top right is <b>m</b>. Press [[M]] and click where you want to start.", "Revisa que la unidad, arriba a la derecha, sea <b>m</b>. Pulsa [[M]] y haz clic donde quieras empezar."),
     ("Point the mouse to the <b>right</b>, type [[4]] and press [[Enter]].", "Apunta con el ratón a la <b>derecha</b>, teclea [[4]] y pulsa [[Enter]]."),
     ("Point <b>down</b>, type [[3]] and press [[Enter]].", "Apunta hacia <b>abajo</b>, teclea [[3]] y pulsa [[Enter]]."),
     ("Point to the <b>left</b>, type [[4]] and press [[Enter]].", "Apunta a la <b>izquierda</b>, teclea [[4]] y pulsa [[Enter]]."),
     ("Click the point where you began. A green ring shows you are on it.", "Haz clic en el punto donde empezaste. Un anillo verde te indica que estás sobre él.")),
  p("The shape closes and its area appears: 12 m².", "La figura se cierra y aparece su área: 12 m²."),
 ]),
 ("units", "Choose the units", "Elige las unidades", "Millimetres, centimetres, metres, or feet and inches.", "Milímetros, centímetros, metros, o pies y pulgadas.", [
  p("Click the unit at the top right and choose another one. You can change it at any time: the drawing keeps its real size and only the numbers change.", "Haz clic en la unidad, arriba a la derecha, y elige otra. Puedes cambiarla cuando quieras: el dibujo conserva su tamaño real y solo cambian los números."),
  h("Typing feet and inches", "Cómo teclear pies y pulgadas"),
  p("With ft-in you can type <b>12'-6 1/2\"</b>, <b>12' 6\"</b> or <b>6 1/2\"</b>. A plain number means inches.", "Con ft-in puedes teclear <b>12'-6 1/2\"</b>, <b>12' 6\"</b> o <b>6 1/2\"</b>. Un número solo significa pulgadas."),
 ]),
 ("projects", "Save, copy and find your projects", "Guarda, copia y encuentra tus proyectos", "Everything saves by itself. Here is where it goes.", "Todo se guarda solo. Aquí te decimos dónde.", [
  p("Easy-Cad saves after every change, so there is nothing to remember. If you like to be sure, {{cmd}}[[S]] saves right now and says so.", "Easy-Cad guarda después de cada cambio, así que no tienes que acordarte. Si quieres estar seguro, {{cmd}}[[S]] guarda al momento y te lo dice."),
  ul(("<b>Try another idea:</b> File ▸ Save a Copy… The copy opens in its own tab and the original stays as it is.", "<b>Probar otra idea:</b> Archivo ▸ Guardar una copia… La copia se abre en su propia pestaña y el original se queda como está."),
     ("<b>Open another project:</b> {{cmd}}[[O]]. Each project has its own tab.", "<b>Abrir otro proyecto:</b> {{cmd}}[[O]]. Cada proyecto tiene su pestaña."),
     ("<b>Change the name:</b> File ▸ Rename…", "<b>Cambiar el nombre:</b> Archivo ▸ Renombrar…"),
     ("<b>Make a backup:</b> File ▸ Show Projects Folder, and copy the files somewhere safe.", "<b>Hacer un respaldo:</b> Archivo ▸ Mostrar carpeta de proyectos, y copia los archivos a un lugar seguro.")),
  tip("Only the latest version is kept. {{cmd}}[[Z]] undoes changes while the project is open, not after you quit.", "Solo se conserva la versión más reciente. {{cmd}}[[Z]] deshace cambios mientras el proyecto está abierto, no después de cerrar la app."),
 ]),
]),
("draw", "Draw", "Dibujar", [
 ("lines", "Lines with and without measurements", "Líneas con y sin medidas", "When to use MLine and when to use Line.", "Cuándo usar MLínea y cuándo usar Línea.", [
  pic("tools", 1400, 636, "The toolbar with the name and key of each tool", "La barra de herramientas con el nombre y la tecla de cada una"),
  ul(("<b>MLine</b> [[M]] shows its length, its angles and the areas it closes, and counts in the totals. Use it for walls.", "<b>MLínea</b> [[M]] muestra su longitud, sus ángulos y las áreas que cierra, y cuenta en los totales. Úsala para muros."),
     ("<b>Line</b> [[L]] is only drawn. Use it for furniture and details.", "<b>Línea</b> [[L]] solo se dibuja. Úsala para muebles y detalles.")),
  h("How to draw", "Cómo dibujar"),
  p("Click where the line starts, then click each next point. [[Esc]] finishes. Or press, drag and release to draw a single line.", "Haz clic donde empieza la línea y luego en cada punto siguiente. [[Esc]] termina. O presiona, arrastra y suelta para dibujar una sola línea."),
  h("Change one into the other", "Convertir una en otra"),
  p("Select the lines, arcs or circles and click [[MLine]] or [[Line]].", "Selecciona las líneas, arcos o círculos y haz clic en [[MLínea]] o [[Línea]]."),
 ]),
 ("exact-lengths", "Type exact lengths", "Teclea medidas exactas", "Point with the mouse, type the number, press Enter.", "Apunta con el ratón, teclea el número y pulsa Enter.", [
  pic("typing", 676, 604, "A line following the mouse while 4.5 m is typed", "Una línea que sigue al ratón mientras se teclea 4.5 m"),
  ol(("Click where the line starts.", "Haz clic donde empieza la línea."), ("Point the mouse in the direction it should go.", "Apunta con el ratón en la dirección que debe llevar."), ("Type the length and press [[Enter]]. Backspace corrects and [[Esc]] clears it.", "Teclea la longitud y pulsa [[Enter]]. Retroceso corrige y [[Esc]] la borra.")),
  h("Already drawn?", "¿Ya la dibujaste?"),
  p("Select the line and type its exact length or angle in the Info panel, then press [[Enter]].", "Selecciona la línea, escribe su longitud o ángulo exacto en el panel Info y pulsa [[Enter]]."),
 ]),
 ("arcs-circles", "Arcs and circles", "Arcos y círculos", "Three clicks for an arc, two for a circle.", "Tres clics para un arco, dos para un círculo.", [
  h("Arc", "Arco"), ol(("Press [[A]] and click the start.", "Pulsa [[A]] y haz clic en el inicio."), ("Click the end.", "Haz clic en el final."), ("Move the mouse to bend the curve and click.", "Mueve el ratón para curvar y haz clic.")),
  p("For an exact arc, type the distance between the ends and press [[Enter]], then type the radius and press [[Enter]].", "Para un arco exacto, teclea la distancia entre los extremos y pulsa [[Enter]]; luego teclea el radio y pulsa [[Enter]]."),
  h("Circle", "Círculo"), p("Press [[C]], click the centre and click again to set the radius. Or type the radius and press [[Enter]].", "Pulsa [[C]], haz clic en el centro y otra vez para fijar el radio. O teclea el radio y pulsa [[Enter]]."),
  h("Change them later", "Cambiarlos después"), p("Select the arc and drag the point in its middle: the ends stay in place. Select the circle and drag a point on its edge to change the radius. For an exact size, type the radius in the Info panel.", "Selecciona el arco y arrastra el punto de en medio: los extremos no se mueven. Selecciona el círculo y arrastra un punto del borde para cambiar el radio. Para una medida exacta, escribe el radio en el panel Info."),
  tip("Arcs join lines at their ends, so they can close a room. Its area includes the curved part.", "Los arcos se unen a las líneas por sus extremos, así que pueden cerrar un cuarto. Su área incluye la parte curva."),
 ]),
 ("text-arrows", "Text and arrows", "Texto y flechas", "Name rooms and point things out.", "Pon nombre a los cuartos y señala detalles.", [
  h("Text", "Texto"), p("Press [[T]], type your text, press [[Enter]] and click where it goes. [[Shift]]+[[Enter]] starts a new line. To change it later, double-click it with Select.", "Pulsa [[T]], escribe el texto, pulsa [[Enter]] y haz clic donde va. [[Shift]]+[[Enter]] empieza otra línea. Para cambiarlo después, haz doble clic en él con Seleccionar."),
  h("Arrow", "Flecha"), p("Press [[W]], or choose [[Arrow]] in the text window. Click the start, then what it points to. With Select you can drag either end.", "Pulsa [[W]], o elige [[Flecha]] en el cuadro de texto. Haz clic en el inicio y luego en lo que señala. Con Seleccionar puedes arrastrar cualquiera de sus extremos."),
  p("The [[Notes]] button shows or hides texts and arrows. They grow with the zoom, like the rest of the drawing.", "El botón [[Notas]] muestra u oculta los textos y las flechas. Crecen con el zoom, como el resto del dibujo."),
 ]),
 ("snap", "Snap, Ortho and Guides", "Snap, Ortho y Guías", "Straight walls and corners that meet.", "Muros rectos y esquinas que coinciden.", [
  ul(("<b>Snap</b> [[G]]: points land on the grid, even when the grid is hidden.", "<b>Snap</b> [[G]]: los puntos caen en la cuadrícula, aunque esté oculta."),
     ("<b>Ortho</b> [[O]]: lines and rotations go in 15° steps.", "<b>Ortho</b> [[O]]: las líneas y los giros van en pasos de 15°."),
     ("<b>Guides</b>: red dashed lines appear when the end lines up with another point.", "<b>Guías</b>: aparecen líneas rojas punteadas cuando el extremo se alinea con otro punto."),
     ("<b>Green ring</b>: marks the exact point where your click will land. Points show up when the mouse is near.", "<b>Anillo verde</b>: marca el punto exacto donde caerá tu clic. Los puntos aparecen al acercar el ratón.")),
 ]),
]),
("edit", "Select and edit", "Seleccionar y editar", [
 ("select", "Select one or many objects", "Selecciona uno o varios objetos", "Click, box and Shift+click.", "Clic, recuadro y Shift+clic.", [
  pic("box", 656, 464, "A selection box around a dining table", "Un recuadro de selección alrededor de un comedor"),
  ul(("Press [[S]] and click an object to select it. Drag it to move it.", "Pulsa [[S]] y haz clic en un objeto para seleccionarlo. Arrástralo para moverlo."),
     ("Drag a box in empty space. To the <b>right</b> it takes what is fully inside; to the <b>left</b>, also what it touches.", "Arrastra un recuadro en un espacio vacío. Hacia la <b>derecha</b> toma lo que queda completo adentro; hacia la <b>izquierda</b>, también lo que toca."),
     ("[[Shift]]+click adds or removes objects. {{cmd}}[[A]] selects everything.", "[[Shift]]+clic agrega o quita objetos. {{cmd}}[[A]] selecciona todo.")),
 ]),
 ("right-click", "The right-click menu", "El menú del clic derecho", "Everything you can do with a selected object.", "Todo lo que puedes hacer con un objeto seleccionado.", [
  pic("menu", 1440, 880, "The right-click menu with notes about its options", "El menú del clic derecho con notas sobre sus opciones"),
  p("With Select on, right-click an object. On a Mac, Control + click works too. The same options are in the Edit menu.", "Con Seleccionar activo, haz clic derecho en un objeto. En Mac también sirve Control + clic. Las mismas opciones están en el menú Edición."),
  ul(('<a href="/help/move/">Move</a>: an exact distance, to the side you choose.', '<a href="/help/move/">Mover</a>: una distancia exacta, hacia el lado que elijas.'),
     ("<b>Copy</b> and <b>Duplicate</b>: paste with {{cmd}}[[V]], or get a copy at once with {{cmd}}[[D]].", "<b>Copiar</b> y <b>Duplicar</b>: pega con {{cmd}}[[V]], u obtén una copia al momento con {{cmd}}[[D]]."),
     ('<a href="/help/group/">Group and ungroup</a>: several pieces become one.', '<a href="/help/group/">Agrupar y desagrupar</a>: varias piezas se vuelven una.'),
     ('<a href="/help/rotate-mirror-scale/">Mirror and scale</a>: flip it or change its size.', '<a href="/help/rotate-mirror-scale/">Reflejar y escalar</a>: voltéalo o cambia su tamaño.'),
     ('<a href="/help/offset/">Offset</a>: a parallel copy, such as the other face of a wall.', '<a href="/help/offset/">Desfase</a>: una copia paralela, como la otra cara de un muro.'),
     ("<b>Delete</b>: {{cmd}}[[Z]] brings it back.", "<b>Eliminar</b>: {{cmd}}[[Z]] lo recupera.")),
 ]),
 ("move", "Move an exact distance", "Mueve una distancia exacta", "Type how far, then pick the side.", "Escribe cuánto y luego elige el lado.", [
  ol(("Right-click the object and choose [[Move…]]", "Haz clic derecho en el objeto y elige [[Mover…]]"), ("Type the distance and press [[Enter]].", "Escribe la distancia y pulsa [[Enter]]."), ("Take the mouse to the side it should go to: left, right, up or down. A green preview shows the result.", "Lleva el ratón al lado hacia donde se mueve: izquierda, derecha, arriba o abajo. Una vista previa verde muestra el resultado."), ("Click to finish, or [[Esc]] to cancel.", "Haz clic para terminar, o [[Esc]] para cancelar.")),
  h("Corner to corner", "De esquina a esquina"),
  p("Right-click near a corner of the object, choose [[Move…]] and then “Without a distance”. The object follows the mouse from that corner and lands exactly on another point.", "Haz clic derecho cerca de una esquina del objeto, elige [[Mover…]] y luego «Sin distancia». El objeto sigue al ratón desde esa esquina y cae justo en otro punto."),
 ]),
 ("offset", "Offset: draw the other face of a wall", "Desfase: la otra cara del muro", "A parallel copy at an exact distance.", "Una copia paralela a una distancia exacta.", [
  ol(("Select a wall or a whole closed shape.", "Selecciona un muro o toda una figura cerrada."), ("Right-click and choose [[Offset…]]", "Haz clic derecho y elige [[Desfase…]]"), ("Type the distance, for example the thickness of the wall.", "Escribe la distancia, por ejemplo el grosor del muro."), ("Click on the side where you want the copy.", "Haz clic del lado donde quieres la copia.")),
  p("It works with lines, arcs, circles and joined shapes. To take a whole shape, right-click one of its lines and choose “Select the whole joined shape”.", "Funciona con líneas, arcos, círculos y figuras unidas. Para tomar toda una figura, haz clic derecho en una de sus líneas y elige «Seleccionar toda la figura unida»."),
 ]),
 ("group", "Group and ungroup", "Agrupar y desagrupar", "Make several pieces behave as one.", "Haz que varias piezas funcionen como una sola.", [
  p("Select the pieces and press {{cmd}}[[G]]. From then on one click selects them all, and they move, turn and copy together. [[Shift]]+{{cmd}}[[G]] separates them.", "Selecciona las piezas y pulsa {{cmd}}[[G]]. Desde ese momento un clic las selecciona todas, y se mueven, giran y copian juntas. [[Shift]]+{{cmd}}[[G]] las separa."),
  tip("Group a piece of furniture before saving it in Elements: every copy you place will be one piece.", "Agrupa un mueble antes de guardarlo en Elementos: cada copia que coloques será una sola pieza."),
 ]),
 ("rotate-mirror-scale", "Rotate, mirror and scale", "Girar, reflejar y escalar", "Turn it, flip it or change its size.", "Gíralo, voltéalo o cambia su tamaño.", [
  h("Rotate", "Girar"), p("[[R]] turns 90° to the right and [[Shift]]+[[R]] to the left. For any other angle, drag the round handle next to the selection or type the angle in the Info panel.", "[[R]] gira 90° a la derecha y [[Shift]]+[[R]] a la izquierda. Para otro ángulo, arrastra el botón redondo junto a la selección o escribe el ángulo en el panel Info."),
  h("Mirror", "Reflejar"), p("Right-click and choose left–right or top–bottom. Text still reads normally. To keep the original, duplicate it first with {{cmd}}[[D]].", "Haz clic derecho y elige izquierda–derecha o arriba–abajo. El texto se sigue leyendo bien. Para conservar el original, duplícalo antes con {{cmd}}[[D]]."),
  h("Scale", "Escalar"), p("Right-click and choose [[Scale…]] Type a percentage, or the width or height you want. The proportions are kept.", "Haz clic derecho y elige [[Escalar…]] Escribe un porcentaje, o el ancho o el alto que quieres. Se conservan las proporciones."),
 ]),
]),
("elements", "Elements", "Elementos", [
 ("save-elements", "Save furniture and use it again", "Guarda muebles y vuelve a usarlos", "Draw it once and keep it for all your projects.", "Dibújalo una vez y tenlo en todos tus proyectos.", [
  pic("elements", 1380, 500, "Elements panel cards with a sofa, a dining table, a bed and a sink", "Tarjetas de Elementos con un sofá, un comedor, una cama y un lavabo"),
  h("Save", "Guardar"), ol(("Select the furniture with a box.", "Selecciona el mueble con un recuadro."), ("Open [[Elements]] with [[E]] and click [[Save selection]].", "Abre [[Elementos]] con [[E]] y haz clic en [[Guardar selección]]."), ("Give it a name.", "Ponle un nombre.")),
  h("Use", "Usar"), p("Click it in Elements, then click where it goes. It keeps its real size.", "Haz clic en él en Elementos y luego donde va. Conserva su tamaño real."),
  ul(("[[R]] turns it before you place it.", "[[R]] lo gira antes de colocarlo."), ("[[Shift]]+click places several.", "[[Shift]]+clic coloca varios."), ("[[Esc]] cancels.", "[[Esc]] cancela.")),
  tip("Imported a DXF? Save the furniture you like from it and build your own collection.", "¿Importaste un DXF? Guarda de ahí los muebles que te gusten y arma tu propia colección."),
 ]),
]),
("measure", "Measurements", "Medidas", [
 ("show-hide", "Show or hide lengths, angles, areas and notes", "Muestra u oculta medidas, ángulos, áreas y notas", "Keep the drawing clean. It also decides what prints.", "Mantén limpio el dibujo. También decide qué se imprime.", [
  p("Use the <b>Show</b> buttons on the left:", "Usa los botones de <b>Mostrar</b>, a la izquierda:"),
  ul(("<b>Lengths</b>: lines and arcs.", "<b>Medidas</b>: líneas y arcos."), ("<b>Angles</b>: corners, and the radius of circles.", "<b>Ángulos</b>: esquinas, y el radio de los círculos."), ("<b>Areas</b>: closed shapes and circles. <b>Fill</b> changes their colour.", "<b>Áreas</b>: figuras cerradas y círculos. <b>Relleno</b> cambia su color."), ("<b>Notes</b>: texts and arrows.", "<b>Notas</b>: textos y flechas.")),
  p("Hiding something never deletes it, and the totals stay the same.", "Ocultar algo nunca lo borra, y los totales no cambian."),
 ]),
 ("missing-areas", "A length or an area doesn't appear", "No aparece una medida o un área", "Four things to check.", "Cuatro cosas que revisar.", [
  ol(("Look at <b>Lengths</b> and <b>Areas</b> on the left: they should be on.", "Revisa que <b>Medidas</b> y <b>Áreas</b>, a la izquierda, estén activos."), ("Zoom in. Labels hide when the line is very short on screen.", "Acércate. Las etiquetas se ocultan cuando la línea se ve muy corta en pantalla."), ("Check the type: a plain Line has no measurements. Select it and click [[MLine]].", "Revisa el tipo: una Línea normal no lleva medidas. Selecciónala y haz clic en [[MLínea]]."), ("For an area, the shape has to be closed. Drag one end onto the other until the green ring appears.", "Para un área, la figura debe estar cerrada. Arrastra un extremo sobre el otro hasta que aparezca el anillo verde.")),
 ]),
]),
("files", "Import and export", "Importar y exportar", [
 ("import-dxf", "Open an AutoCAD plan (DXF)", "Abre un plano de AutoCAD (DXF)", "Choose layers, check the size and start measuring.", "Elige capas, revisa el tamaño y empieza a medir.", [
  ol(("Choose File ▸ Import DXF (AutoCAD)…", "Elige Archivo ▸ Importar DXF (AutoCAD)…"), ("Check the size of the drawing. If it looks wrong, choose another unit.", "Revisa el tamaño del dibujo. Si no es correcto, elige otra unidad."), ("Keep only the layers you need.", "Deja solo las capas que necesites."), ("Click [[Import]]. It opens as a new project and your file isn't changed.", "Haz clic en [[Importar]]. Se abre como un proyecto nuevo y tu archivo no se modifica.")),
  h("Measure only what you need", "Mide solo lo que necesites"), p("The plan comes in as plain lines. Select the walls of a room and click [[MLine]] to see their lengths and area.", "El plano entra como líneas sin medida. Selecciona los muros de un cuarto y haz clic en [[MLínea]] para ver sus longitudes y su área."),
  h("What isn't imported", "Qué no se importa"), p("Texts, dimensions, hatches and 3D objects. If you have a DWG, save it as DXF first from AutoCAD or another program.", "Textos, cotas, sombreados y objetos 3D. Si tienes un DWG, guárdalo antes como DXF desde AutoCAD u otro programa."),
 ]),
 ("export", "Export to DXF, SVG, CSV or PDF", "Exporta a DXF, SVG, CSV o PDF", "Which format to choose.", "Qué formato elegir.", [
  table((("Format", "Formato"), ("Use it for", "Úsalo para")), (("<b>DXF</b>", "<b>DXF</b>"), ("AutoCAD and other CAD programs. Lines, measurements, areas and notes go on separate layers.", "AutoCAD y otros programas de CAD. Las líneas, medidas, áreas y notas van en capas separadas.")), (("<b>SVG</b>", "<b>SVG</b>"), ("Design programs and web pages.", "Programas de diseño y páginas web.")), (("<b>CSV</b>", "<b>CSV</b>"), ("The list of lengths and areas, for Excel.", "La lista de longitudes y áreas, para Excel.")), (("<b>PDF</b>", "<b>PDF</b>"), ("A plan to scale, ready to print. It is in the Print window.", "Un plano a escala, listo para imprimir. Está en la ventana Imprimir."))),
  p("DXF, SVG and CSV are in the File menu.", "DXF, SVG y CSV están en el menú Archivo."),
 ]),
]),
("print", "Print", "Imprimir", [
 ("print-to-scale", "Print to scale", "Imprime a escala", "Choose the paper, bring the plan closer and set the scale.", "Elige el papel, acerca el plano y ajusta la escala.", [
  pic("sheet", 1420, 940, "The page preview with the scale going from 1:53.7 to 1:50", "La vista previa de la hoja, con la escala que pasa de 1:53.7 a 1:50"),
  ol(("Press {{cmd}}[[P]].", "Pulsa {{cmd}}[[P]]."), ("Choose the paper and whether it goes landscape or portrait.", "Elige el papel y si va horizontal o vertical."), ("Rest the mouse on the part you want and use {{cmd}} + scroll to make it larger. The scale changes with you. Drag to move it.", "Pon el ratón sobre la parte que quieres y usa {{cmd}} + rueda para agrandarla. La escala cambia contigo. Arrastra para moverla."), ("When you are close, click the usual scale that appears, such as [[1:50]].", "Cuando estés cerca, haz clic en la escala normal que aparece, como [[1:50]]."), ("Click [[Print…]] or [[Save PDF…]]", "Haz clic en [[Imprimir…]] o [[Guardar PDF…]]")),
  tip("Save PDF keeps the exact size of the paper. It is the best option for a 60 × 90 cm plan at a copy shop.", "Guardar PDF conserva el tamaño exacto del papel. Es la mejor opción para llevar un plano de 60 × 90 cm a un centro de copiado."),
 ]),
 ("check-scale", "Check that the scale is right", "Comprueba que la escala sea correcta", "The ruler trick.", "El truco de la regla.", [
  pic("ruler", 684, 208, "The graphic scale next to a ruler: 2 metres measure 4 centimetres", "La escala gráfica junto a una regla: 2 metros miden 4 centímetros"),
  p("Measure the graphic bar at the bottom of the sheet with a ruler. At 1:50, 2 metres measure 4 cm.", "Mide con una regla la barra gráfica al pie de la hoja. A 1:50, 2 metros miden 4 cm."),
  p("If it doesn't match, the printer changed the size. Print again at <b>100%</b> and turn off “Fit to page” or “Scale to fit”.", "Si no coincide, la impresora cambió el tamaño. Imprime otra vez al <b>100 %</b> y desactiva «Ajustar a la página»."),
 ]),
 ("several-plans", "Several plans from one drawing", "Varios planos de un mismo dibujo", "Each plan keeps its part, scale and details.", "Cada plano guarda su zona, su escala y sus datos.", [
  ol(("In the Print window, click [[+ New plan]].", "En la ventana Imprimir, haz clic en [[+ Nuevo plano]]."), ("Choose its part of the drawing and its scale.", "Elige su zona del dibujo y su escala."), ("Fill in its contents and sheet number. The project, client and location are already copied.", "Llena su contenido y número de plano. El proyecto, el cliente y la ubicación ya vienen copiados.")),
  p("Click a number (A-01, A-02…) to go back to that plan. If you change the drawing, the plans show the change and you don't fill anything in again.", "Haz clic en un número (A-01, A-02…) para volver a ese plano. Si cambias el dibujo, los planos muestran el cambio y no vuelves a llenar nada."),
 ]),
 ("title-block", "Your logo and the plan's details", "Tu logo y los datos del plano", "What goes in the strip at the bottom of the sheet.", "Lo que va en la franja al pie de la hoja.", [
  ul(("<b>For each plan:</b> project, client, location, contents and sheet number.", "<b>De cada plano:</b> proyecto, cliente, ubicación, contenido y número de plano."), ("<b>For all your plans:</b> your company, who drew it and your logo. You fill them in once.", "<b>De todos tus planos:</b> tu empresa, quién dibujó y tu logo. Los llenas una sola vez."), ("<b>By themselves:</b> the scale, the units and the date.", "<b>Se ponen solos:</b> la escala, las unidades y la fecha.")),
  h("The logo", "El logo"), p("Use an SVG, PNG or JPG file. SVG, or PNG with a transparent background, looks best. If Easy-Cad says the SVG has text, convert the text to outlines in your design program and save it again, or use a PNG.", "Usa un archivo SVG, PNG o JPG. Se ve mejor en SVG, o en PNG con fondo transparente. Si Easy-Cad avisa que el SVG tiene texto, convierte el texto en contornos en tu programa de diseño y guárdalo otra vez, o usa un PNG."),
 ]),
]),
("more", "Shortcuts and more", "Atajos y más", [
 ("shortcuts", "Keyboard shortcuts", "Atajos de teclado", "The keys worth learning.", "Las teclas que vale la pena aprender.", [
  h("Tools", "Herramientas"), table((("Key", "Tecla"), ("What it does", "Qué hace")), *[((f"[[{k}]]", f"[[{k}]]"), (e, s)) for k, e, s in [("M","MLine, with measurements","MLínea, con medidas"),("L","Line, without measurements","Línea, sin medidas"),("A","Arc","Arco"),("C","Circle","Círculo"),("T","Text","Texto"),("W","Arrow","Flecha"),("S","Select","Seleccionar"),("P","Pan: moves the view","Mover: mueve la vista"),("E","Elements","Elementos")]]),
  h("Edit", "Editar"), table((("Keys", "Teclas"), ("What they do", "Qué hacen")), *[((k, k), (e, s)) for k, e, s in [("{{cmd}}[[Z]]","Undo","Deshacer"),("[[Shift]]+{{cmd}}[[Z]]","Redo","Rehacer"),("{{cmd}}[[C]] / {{cmd}}[[V]]","Copy / paste","Copiar / pegar"),("{{cmd}}[[D]]","Duplicate","Duplicar"),("{{cmd}}[[G]]","Group","Agrupar"),("[[R]]","Rotate 90°","Girar 90°"),("[[Esc]]","Cancel or finish","Cancelar o terminar")]]),
  h("View and files", "Vista y archivos"), table((("Keys", "Teclas"), ("What they do", "Qué hacen")), *[((k, k), (e, s)) for k, e, s in [("[[F]]","See the whole drawing","Ver todo el dibujo"),("[[G]] / [[O]]","Snap / Ortho on or off","Activar o quitar Snap / Ortho"),("{{cmd}}[[S]]","Save now","Guardar al momento"),("{{cmd}}[[O]]","Open a project","Abrir un proyecto"),("{{cmd}}[[P]]","Print","Imprimir")]]),
  tip("Keys not working? Click the drawing first: you may still be typing in a field of the panel.", "¿No responden las teclas? Haz clic primero en el dibujo: quizá sigues escribiendo en un campo del panel."),
 ]),
 ("language", "Language and button tips", "Idioma y ayuda de los botones", "English or Spanish, with or without tips.", "Español o inglés, con o sin ayuda.", [
  p("Change the language in the <b>Language</b> menu. Menus, buttons and help change right away.", "Cambia el idioma en el menú <b>Idioma</b>. Los menús, los botones y la ayuda cambian al instante."),
  p("In Settings you can also turn off the tips that appear when the mouse rests on a button.", "En Ajustes también puedes quitar la ayuda que aparece al dejar el ratón sobre un botón."),
 ]),
 ("trial", "Free trial and purchase", "Prueba gratis y compra", "7 days to try everything, then a single payment.", "7 días para probar todo y después un solo pago.", [
  p("You can use every feature free for 7 days. After that you buy Easy-Cad once, in the store you got it from. There are no automatic charges and no subscription. Each version (Mac, Windows, Android) is bought separately.", "Puedes usar todas las funciones gratis durante 7 días. Después compras Easy-Cad una sola vez, en la tienda donde la descargaste. No hay cobros automáticos ni suscripción. Cada versión (Mac, Windows, Android) se compra por separado."),
  h("I already bought it and it still asks me", "Ya la compré y me la sigue pidiendo"), p("Check that you are signed in to the store with the same account you bought it with, connect to the internet and choose “I Already Bought It — Check Again”.", "Comprueba que iniciaste sesión en la tienda con la misma cuenta con la que la compraste, conéctate a internet y elige «Ya la compré: comprobar de nuevo»."),
 ]),
]),
]

KEYSTYLE = {}
def marks(s, lang):
    s = s.replace("{{cmd}}[[", '<kbd class="cmd">⌘</kbd><kbd>').replace("{{cmd}}", '<kbd class="cmd">⌘</kbd>')
    # a key joined to {{cmd}} was opened above; the rest are plain
    s = re.sub(r'</kbd><kbd>([^\[\]<]+)\]\]', r'</kbd> <kbd>\1</kbd>', s)
    return re.sub(r"\[\[([^\]]+)\]\]", r"<kbd>\1</kbd>", s)
def two(en, es): return f'<span lang="en">{marks(en,"en")}</span><span lang="es">{marks(es,"es")}</span>'
def plain(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\[\[|\]\]", "", s.replace("{{cmd}}", "⌘"))).strip()

def block(b):
    k = b[0]
    if k == "p": return f"<p>{two(*b[1:])}</p>"
    if k == "h": return f"<h2>{two(*b[1:])}</h2>"
    if k == "tip": return f'<p class="tip">{two(*b[1:])}</p>'
    if k in ("ol", "ul"): return f"<{k}>" + "".join(f"<li>{two(*i)}</li>" for i in b[1]) + f"</{k}>"
    if k == "table":
        head, *rows = b[1]
        return '<div class="tw"><table><thead><tr>' + "".join(f"<th>{two(*c)}</th>" for c in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{two(*c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"
    if k == "pic":
        _, n, w, hg, en, es = b
        return "".join(f'<figure lang="{l}" style="max-width:{w//2}px"><img src="/help/img/{n}-{l}.webp" width="{w}" height="{hg}" alt="{html.escape(a)}" loading="lazy"></figure>' for l, a in (("en", en), ("es", es)))
    raise ValueError(k)

LOGO = '<svg width="38" height="38" viewBox="0 0 108 108" aria-hidden="true"><rect width="108" height="108" rx="26" fill="#1F3A93"></rect><path d="M30 72 L78 72 L30 32 Z" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"></path><g fill="#FFD43B"><circle cx="30" cy="72" r="6"></circle><circle cx="78" cy="72" r="6"></circle><circle cx="30" cy="32" r="6"></circle></g><path d="M30 85 L78 85 M30 81 L30 89 M78 81 L78 89" stroke="#FFD43B" stroke-width="3" stroke-linecap="round"></path></svg>'

def toc(current=None):
    out = []
    for sid, en, es, arts in SECTIONS:
        here = any(a[0] == current for a in arts)
        links = "".join(f'<li><a href="/help/{a[0]}/"{" aria-current=page" if a[0]==current else ""}>{two(a[1],a[2])}</a></li>' for a in arts)
        out.append(f'<details{" open" if here or current is None else ""}><summary>{two(en,es)}</summary><ul>{links}</ul></details>')
    return "".join(out)

def page(path, ten, tes, den, des, body, current=None):
    t = f"""<!DOCTYPE html>
<html lang="en" data-lang="en" data-ten="{html.escape(ten)}" data-tes="{html.escape(tes)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(ten)}</title>
<meta name="description" content="{html.escape(den)}">
<link rel="canonical" href="https://easy-cad.top{path}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/help/help.css">
<script src="/help/help.js"></script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="Easy-Cad home">{LOGO}<span>Easy-<b>Cad</b></span></a>
<nav class="nav" aria-label="Main">
<a class="hide-sm" href="/#features">{two("Features","Funciones")}</a>
<a class="hide-sm" href="/#download">{two("Download","Descargar")}</a>
<a href="/help/" aria-current="true">{two("Help","Ayuda")}</a>
<div class="lang" role="group" aria-label="Language / Idioma"><button type="button" id="b-en">English</button><button type="button" id="b-es">Español</button></div>
</nav></div></header>
<div class="wrap cols">
<aside class="toc"><details class="all" open><summary>{two("Contents","Contenido")}</summary>{toc(current)}
<p class="ask"><a href="mailto:{MAIL}?subject=Easy-Cad">{two("Contact us","Contáctanos")}</a></p></details></aside>
<main>{body}</main>
</div>
<footer><div class="wrap">
<span>© 2026 Alfonso Francisco Romero Pérez · AR Global<br><small>{two("AutoCAD is a registered trademark of Autodesk, Inc. Easy-Cad is not affiliated with Autodesk.","AutoCAD es una marca registrada de Autodesk, Inc. Easy-Cad no está afiliada a Autodesk.")}</small></span>
<span class="links"><a href="/privacy/">{two("Privacy Policy","Aviso de Privacidad")}</a><a href="/terms/">{two("Terms of Service","Términos de servicio")}</a><a href="mailto:{MAIL}">{MAIL}</a></span>
</div></footer>
</body></html>
"""
    f = ROOT / path.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(t, encoding="utf-8")

CONTACT = f'<div class="contact"><h2>{two("Still stuck?","¿Sigues con dudas?")}</h2><p>{two("Write to us and tell us what you were trying to do. A screenshot helps a lot.","Escríbenos y cuéntanos qué querías hacer. Una captura de pantalla ayuda mucho.")}</p><a class="btn" href="mailto:{MAIL}?subject=Easy-Cad">{MAIL}</a></div>'

def build():
    for d in OUT.iterdir() if OUT.exists() else []:
        if d.is_dir() and d.name != "img": shutil.rmtree(d)
    secs = []
    for sid, en, es, arts in SECTIONS:
        items = "".join(
            f'<li data-k="{html.escape(plain(" ".join([a[1],a[2],a[3],a[4]]+[x for b in a[5] if b[0] in ("p","h","tip") for x in b[1:]])).lower())}"><a href="/help/{a[0]}/">{two(a[1],a[2])}</a><p>{two(a[3],a[4])}</p></li>' for a in arts)
        secs.append(f'<section id="{sid}"><h2>{two(en,es)}</h2><ul class="arts">{items}</ul></section>')
    page("/help/", "Easy-Cad help · Using Easy-Cad", "Ayuda de Easy-Cad · Cómo usar Easy-Cad", "Short guides to draw, measure, edit and print to scale with Easy-Cad on Mac and Windows.", "", f"""
<h1>{two("Using Easy-Cad","Cómo usar Easy-Cad")}</h1>
<p class="lead">{two("Short guides for Easy-Cad on Mac and Windows.","Guías cortas de Easy-Cad para Mac y Windows.")}</p>
<label class="find"><span class="vh">{two("Search the help","Buscar en la ayuda")}</span><input id="q" type="search" data-en="What do you want to do?" data-es="¿Qué quieres hacer?" autocomplete="off"></label>
<p id="none" hidden>{two("Nothing found. Try another word, or write to us below.","No encontramos nada. Prueba con otra palabra o escríbenos abajo.")}</p>
{"".join(secs)}{CONTACT}""")
    flat = [(s, a) for s in SECTIONS for a in s[3]]
    for i, (s, a) in enumerate(flat):
        slug, en, es, sen, ses, blocks = a
        prev = flat[i-1][1] if i else None
        nxt = flat[i+1][1] if i+1 < len(flat) else None
        go = lambda x, c, e, sp: f'<a class="{c}" href="/help/{x[0]}/"><small>{two(e,sp)}</small>{two(x[1],x[2])}</a>' if x else "<span></span>"
        page(f"/help/{slug}/", f"{en} · Easy-Cad help", f"{es} · Ayuda de Easy-Cad", sen, ses,
             f'<p class="crumb"><a href="/help/">{two("Help","Ayuda")}</a> › <a href="/help/#{s[0]}">{two(s[1],s[2])}</a></p><article><h1>{two(en,es)}</h1><p class="lead">{two(sen,ses)}</p>{"".join(block(b) for b in blocks)}</article><nav class="pn" aria-label="More">{go(prev,"pv","Previous","Anterior")}{go(nxt,"nx","Next","Siguiente")}</nav>{CONTACT}', slug)
    print(len(flat), "articles")

build()
