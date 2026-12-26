"""One set of outline icons, drawn for this app: 24 by 24, a 1.8 stroke, in any colour of the look."""
from PySide6.QtCore import QByteArray, QRectF, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

PATHS = {
    "folder": "<path d='M3 7.2A2.2 2.2 0 0 1 5.2 5h3.6l2.3 2.6h7.7A2.2 2.2 0 0 1 21 9.8v7A2.2 2.2 0 0 1 18.8 19H5.2A2.2 2.2 0 0 1 3 16.8z'/>",
    "savings": "<path d='M4 4v16h16'/><path d='M8.5 7v9M13 10.5V16M17.5 13.5V16'/>",
    "convert": "<path d='M4 9h15l-3.8-3.8M20 15H5l3.8 3.8'/>",
    "compare": "<rect x='3' y='5.5' width='18' height='13' rx='2.2'/><path d='M12 3v18'/>",
    "settings": "<path d='M4 7.5h8.5M17.5 7.5H20M4 16.5h2.5M11.5 16.5H20'/><circle cx='15' cy='7.5' r='2.5'/><circle cx='9' cy='16.5' r='2.5'/>",
    "target": "<circle cx='12' cy='12' r='8.5'/><circle cx='12' cy='12' r='4.3'/><circle cx='12' cy='12' r='.6'/>",
    "film": "<rect x='3.5' y='5' width='17' height='14' rx='2.2'/><path d='M8 5v14M16 5v14M3.5 9.7H8M3.5 14.3H8M16 9.7h4.5M16 14.3h4.5'/>",
    "shield": "<path d='M12 3.2l7.3 2.8v5.3c0 4.5-3 7.8-7.3 9.5-4.3-1.7-7.3-5-7.3-9.5V6z'/><path d='M8.8 12l2.3 2.3 4.2-4.4'/>",
    "document": "<path d='M13.5 3.5H7.2A1.7 1.7 0 0 0 5.5 5.2v13.6a1.7 1.7 0 0 0 1.7 1.7h9.6a1.7 1.7 0 0 0 1.7-1.7V8.5zM13.5 3.5v5h5M9 13h6M9 16.5h4'/>",
    "code": "<path d='M8.5 7.5L4 12l4.5 4.5M15.5 7.5L20 12l-4.5 4.5'/>",
    "coffee": "<path d='M4.5 9h12v5.5a4.5 4.5 0 0 1-4.5 4.5H9a4.5 4.5 0 0 1-4.5-4.5zM16.5 10.5h1.3a2.5 2.5 0 0 1 0 5h-1.5M8.5 3.5V6M12.5 3.5V6'/>",
    "licence": "<circle cx='12' cy='12' r='8.5'/><path d='M14.7 9.3a3.8 3.8 0 1 0 0 5.4'/>",
    "parts": "<path d='M12 3.3l7.5 4.2v9L12 20.7l-7.5-4.2v-9zM4.5 7.5L12 11.7l7.5-4.2M12 11.7v9'/>",
    "info": "<circle cx='12' cy='12' r='8.5'/><path d='M12 11.3v4.7M12 8v.1'/>",
    "open": "<path d='M8 16L17 7M9.5 7H17v7.5'/>",
    "copy": "<rect x='8.5' y='8.5' width='11' height='11' rx='2'/><path d='M15.5 8.5V6.5a2 2 0 0 0-2-2h-7a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h2'/>",
}


def pixmap(name, colour, size=20, scale=2.0):
    """The icon at size, drawn scale times larger so it stays sharp on a high-resolution screen."""
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{colour}' "
           f"stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>{PATHS[name]}</svg>")
    pm = QPixmap(round(size * scale), round(size * scale))
    pm.fill(Qt.transparent)
    painter = QPainter(pm)
    QSvgRenderer(QByteArray(svg.encode())).render(painter, QRectF(0, 0, pm.width(), pm.height()))
    painter.end()
    pm.setDevicePixelRatio(scale)
    return pm


def icon(name, colour, size=20, gap=0):
    """For a button. gap is extra room between the icon and the text, which Qt has no setting for."""
    pm = pixmap(name, colour, size)
    if gap:
        wide = QPixmap(pm.width() + round(gap * pm.devicePixelRatio()), pm.height())
        wide.setDevicePixelRatio(pm.devicePixelRatio())
        wide.fill(Qt.transparent)
        painter = QPainter(wide)
        painter.drawPixmap(0, 0, pm)
        painter.end()
        pm = wide
    return QIcon(pm)
