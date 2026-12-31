"""Hace el sitio de Zomcobak (es/en). Uso: python3 tool/build_site.py ."""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
EMAIL = 'codezun@gmail.com'
DEV = 'Jose Zuniga'
PKG = 'com.zomcobak.juego'
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
DATE = {'es': '31 de diciembre de 2026', 'en': 'December 31, 2026'}
GPRIV = {l: f'https://policies.google.com/privacy?hl={l}' for l in ('es', 'en')}
GPART = {l: f'https://policies.google.com/technologies/partner-sites?hl={l}' for l in ('es', 'en')}
GREF = {l: f'https://support.google.com/googleplay/answer/2479637?hl={l}' for l in ('es', 'en')}

NAV = {
    'es': [('privacidad.html', 'Privacidad'), ('terminos.html', 'Términos'), ('eliminar-datos.html', 'Eliminar datos'), ('contacto.html', 'Contacto')],
    'en': [('privacy.html', 'Privacy'), ('terms.html', 'Terms'), ('delete-data.html', 'Delete data'), ('contact.html', 'Contact')],
}


def card(title, body, dot=''):
    return f'<section class="card"><h2><span class="dot {dot}"></span>{title}</h2>\n{body}\n</section>\n'


def page(name, lang, twin, title, intro, body, updated=True):
    es = lang == 'es'
    other, label = ('en', 'English') if es else ('es', 'Español')
    home = 'index.html' if es else 'index-en.html'
    nav = ' · '.join(f'<a href="{h}">{t}</a>' for h, t in NAV[lang])
    by = 'Desarrollado por' if es else 'Developed by'
    up = ('Última actualización: ' if es else 'Last updated: ') + DATE[lang]
    up = f'<p class="updated">{up}</p>' if updated else ''
    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Zomcobak</title>
<meta name="description" content="{intro}">
<meta name="theme-color" content="#1A0605">
<link rel="icon" href="assets/logo.png" type="image/png">
<link rel="alternate" hreflang="{other}" href="{twin}">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="hero">
  <div class="wrap">
    <div class="top">
      <a class="brand" href="{home}"><img src="assets/logo.png" alt=""><span>Zomcobak</span></a>
      <a class="lang" href="{twin}" hreflang="{other}">{label}</a>
    </div>
    <h1>{title}</h1>
    <p>{intro}</p>
    {up}
  </div>
</header>
<main>
{body}</main>
<footer>
  <p>{nav}</p>
  <p>Zomcobak · {by} {DEV} · {MAIL}</p>
</footer>
</body>
</html>
'''
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(html)


# ------------------------------------------------------------------ privacidad
privacy_es = (
    card('En pocas palabras', '''<p>Zomcobak es un juego para Android. No pide crear una cuenta, no tiene servidores propios y no usa
analíticas propias. Tu partida se guarda <strong>en tu teléfono</strong>.</p>
<p>El juego muestra anuncios de Google AdMob y ofrece compras opcionales por Google Play. Para eso, Google recibe
los datos que se explican abajo. El desarrollador no recibe esos datos de cada persona.</p>
<div class="pills"><span class="pill">Sin cuentas</span><span class="pill">Sin servidores propios</span><span class="pill">Con anuncios</span><span class="pill">Compras opcionales</span></div>''')
    + card('Quién es responsable', f'''<p>Zomcobak es desarrollado por <strong>{DEV}</strong> (desarrollador independiente).
Contacto: {MAIL}.</p>
<p>Esta política aplica al juego Zomcobak para Android (paquete <code>{PKG}</code>).</p>''')
    + card('Qué guarda el juego en tu teléfono', '''<ul>
<li><strong>Tu partida:</strong> lugar, salud, mochila, armas, nivel, días, vehículos y compañeros.</li>
<li><strong>Tus ajustes:</strong> idioma, dificultad, calidad, volumen, sensibilidad y posición de los botones.</li>
<li><strong>Tu tienda:</strong> qué compraste, cajas sin abrir, y el traje y color de armas que elegiste.</li>
</ul>
<p>Estos datos están en la carpeta privada del juego y no se envían al desarrollador.</p>''')
    + card('Anuncios (Google AdMob)', f'''<p>Hay dos tipos de anuncios:</p>
<ul>
<li><strong>Con premio:</strong> son voluntarios. Los ves solo si tocas el botón para recibir algo a cambio.</li>
<li><strong>Automáticos:</strong> pueden salir de vez en cuando en las pausas del juego: al volver a intentarlo después de morir, al despertar después de dormir o al salir al menú. La compra «Quitar anuncios» los quita.</li>
</ul>
<p>Para mostrar y medir los anuncios y evitar fraudes, Google puede recopilar: el <strong>identificador de
publicidad</strong> y otros identificadores del dispositivo, la <strong>dirección IP</strong> (que permite estimar una
ubicación aproximada), datos técnicos y de diagnóstico, y cómo interactúas con los anuncios y la app.</p>
<p>«Quitar anuncios» quita los anuncios automáticos, pero los de premio siguen disponibles. Por eso AdMob sigue
funcionando y puede recibir esos datos.</p>
<h3>Tus opciones</h3>
<ul>
<li>Donde la ley lo exige (por ejemplo, en Europa), el juego muestra el formulario de Google antes de cargar anuncios.
Puedes cambiar tu respuesta en <strong>Tienda → Opciones de privacidad de los anuncios</strong>.</li>
<li>En cualquier país puedes restablecer o borrar tu identificador de publicidad en los ajustes de Google de tu teléfono.</li>
</ul>
<p>Más información: <a href="{GPART['es']}">cómo usa Google los datos de las apps que usan sus servicios</a>
y <a href="{GPRIV['es']}">Política de Privacidad de Google</a>.</p>''', 'amber')
    + card('Compras (Google Play)', f'''<p>Las compras son opcionales y las cobra Google Play. El juego recibe de Google qué producto se compró
y un comprobante, para entregarlo y poder restaurarlo. <strong>No recibe los datos de tu tarjeta.</strong>
Aplica la <a href="{GPRIV['es']}">Política de Privacidad de Google</a>.</p>''', 'amber')
    + card('Permisos de Android', '''<table><tr><th>Permiso</th><th>Para qué</th></tr>
<tr><td>Internet y estado de la red</td><td>Anuncios y compras. Se puede jugar sin conexión.</td></tr>
<tr><td>Identificador y servicios de publicidad</td><td>Los usa Google AdMob.</td></tr>
<tr><td>Facturación de Google Play</td><td>Comprar y restaurar compras.</td></tr>
<tr><td>Vibración</td><td>Efectos del juego. Se puede apagar en Ajustes.</td></tr></table>
<p>El juego no pide acceso a tu ubicación precisa, cámara, micrófono, contactos ni archivos.</p>''')
    + card('Conservación y eliminación', f'''<p>Tus datos siguen en el teléfono hasta que los borres o desinstales el juego. Los pasos están en
<a href="eliminar-datos.html">Eliminar tus datos</a>. Los datos de anuncios y compras los conserva Google según su
<a href="{GPRIV['es']}">política de privacidad</a>.</p>''')
    + card('Menores de edad', '''<p>Zomcobak contiene violencia y sangre y está dirigido a personas de <strong>18 años o más</strong>.
No está dirigido a menores.</p>''', 'coral')
    + card('Cambios y contacto', f'''<p>Si esta política cambia, se publicará aquí con una nueva fecha. Para preguntas o solicitudes sobre
privacidad, escribe a {MAIL}.</p>'''))

privacy_en = (
    card('In short', '''<p>Zomcobak is a game for Android. It does not ask you to create an account, has no servers of its own and uses no
analytics of its own. Your saved game is stored <strong>on your phone</strong>.</p>
<p>The game shows Google AdMob ads and offers optional purchases through Google Play. For that, Google receives the data
explained below. The developer does not receive that data about individual players.</p>
<div class="pills"><span class="pill">No accounts</span><span class="pill">No servers of our own</span><span class="pill">Contains ads</span><span class="pill">Optional purchases</span></div>''')
    + card('Who is responsible', f'''<p>Zomcobak is developed by <strong>{DEV}</strong> (independent developer). Contact: {MAIL}.</p>
<p>This policy applies to the Zomcobak game for Android (package <code>{PKG}</code>).</p>''')
    + card('What the game stores on your phone', '''<ul>
<li><strong>Your saved game:</strong> location, health, backpack, weapons, level, days, vehicles and companions.</li>
<li><strong>Your settings:</strong> language, difficulty, quality, volume, sensitivity and button positions.</li>
<li><strong>Your store:</strong> what you bought, unopened crates, and the outfit and weapon finish you chose.</li>
</ul>
<p>This data is kept in the game's private folder and is not sent to the developer.</p>''')
    + card('Ads (Google AdMob)', f'''<p>There are two kinds of ads:</p>
<ul>
<li><strong>Reward ads:</strong> these are voluntary. You only see one if you tap the button to get something in return.</li>
<li><strong>Automatic ads:</strong> these may appear from time to time during breaks in the game: when you try again after dying, when you wake up after sleeping, or when you exit to the menu. The “Remove ads” purchase removes them.</li>
</ul>
<p>To show and measure ads and prevent fraud, Google may collect: the <strong>advertising ID</strong> and other device
identifiers, the <strong>IP address</strong> (which can be used to estimate an approximate location), technical and
diagnostic data, and how you interact with ads and the app.</p>
<p>“Remove ads” removes automatic ads, but reward ads remain available. AdMob therefore keeps running and may still
receive that data.</p>
<h3>Your choices</h3>
<ul>
<li>Where the law requires it (for example, in Europe), the game shows Google's form before loading ads. You can change
your answer in <strong>Store → Ad privacy options</strong>.</li>
<li>In any country, you can reset or delete your advertising ID in your phone's Google settings.</li>
</ul>
<p>More information: <a href="{GPART['en']}">how Google uses data from apps that use its services</a>
and <a href="{GPRIV['en']}">Google's Privacy Policy</a>.</p>''', 'amber')
    + card('Purchases (Google Play)', f'''<p>Purchases are optional and are charged by Google Play. The game receives from Google which product was
bought and a proof of purchase, in order to deliver and restore it. <strong>It does not receive your card details.</strong>
<a href="{GPRIV['en']}">Google's Privacy Policy</a> applies.</p>''', 'amber')
    + card('Android permissions', '''<table><tr><th>Permission</th><th>What for</th></tr>
<tr><td>Internet and network state</td><td>Ads and purchases. The game can be played offline.</td></tr>
<tr><td>Advertising ID and ad services</td><td>Used by Google AdMob.</td></tr>
<tr><td>Google Play billing</td><td>Making and restoring purchases.</td></tr>
<tr><td>Vibration</td><td>Game effects. You can turn it off in Settings.</td></tr></table>
<p>The game does not ask for access to your precise location, camera, microphone, contacts or files.</p>''')
    + card('Retention and deletion', f'''<p>Your data stays on the phone until you delete it or uninstall the game. The steps are in
<a href="delete-data.html">Delete your data</a>. Google keeps ad and purchase data according to its
<a href="{GPRIV['en']}">privacy policy</a>.</p>''')
    + card('Minors', '''<p>Zomcobak contains violence and blood and is intended for people <strong>aged 18 or over</strong>.
It is not directed at minors.</p>''', 'coral')
    + card('Changes and contact', f'''<p>If this policy changes, it will be published here with a new date. For privacy questions or requests,
write to {MAIL}.</p>'''))

# -------------------------------------------------------------------- términos
terms_es = (
    card('Aceptación', '<p>Al usar Zomcobak aceptas estos términos. Si no estás de acuerdo, no uses el juego.</p>')
    + card('El juego', '''<p>Zomcobak es un juego de supervivencia y ficción, con violencia y sangre, para personas de 18 años o más.
Es gratis y contiene anuncios y compras opcionales. La sangre se puede quitar en Ajustes.</p>''')
    + card('Compras', f'''<ul>
<li>Los precios y el pago los maneja <strong>Google Play</strong>. Son compras únicas, no suscripciones.</li>
<li><strong>Quitar anuncios, Paquete inicial, Trajes y Armas de lujo</strong> son para siempre y se pueden restaurar con
la misma cuenta de Google Play.</li>
<li><strong>Quitar anuncios</strong> quita los anuncios automáticos, que solo salen en las pausas. Los de premio siguen, si los quieres ver.</li>
<li><strong>Caja de suministros:</strong> se puede comprar varias veces, de a una. Una vez abierta, se gasta y no se puede restaurar.</li>
<li>Lo que se compra solo sirve dentro del juego y no se puede cambiar por dinero.</li>
</ul>
<p>Los reembolsos siguen las <a href="{GREF['es']}">políticas de Google Play</a>. Si una compra se reembolsa, su contenido
puede dejar de estar disponible.</p>''', 'amber')
    + card('Tu partida', '''<p>La partida se guarda solo en tu teléfono. Si desinstalas el juego, borras sus datos o pierdes el teléfono,
no se puede recuperar.</p>''')
    + card('Uso permitido', '''<p>No uses el juego para fines ilegales ni intentes alterar las compras o los anuncios. No lo copies ni lo
redistribuyas, salvo lo que permita la ley o la licencia de cada recurso.</p>''')
    + card('Garantías y responsabilidad', '''<p>El juego se ofrece «tal cual». En la medida que lo permita la ley, el desarrollador no responde por la
pérdida de partidas ni por daños indirectos derivados de su uso. Esto no limita los derechos que la ley te da como consumidor.</p>''')
    + card('Cambios y contacto', f'<p>Estos términos pueden cambiar; la versión vigente estará siempre aquí. Contacto: {MAIL}.</p>'))

terms_en = (
    card('Acceptance', '<p>By using Zomcobak you accept these terms. If you do not agree, do not use the game.</p>')
    + card('The game', '''<p>Zomcobak is a fictional survival game with violence and blood, for people aged 18 or over. It is free and
contains ads and optional purchases. Blood can be turned off in Settings.</p>''')
    + card('Purchases', f'''<ul>
<li>Prices and payment are handled by <strong>Google Play</strong>. These are one-time purchases, not subscriptions.</li>
<li><strong>Remove ads, Starter pack, Outfits and Luxury weapons</strong> are permanent and can be restored with the same
Google Play account.</li>
<li><strong>Remove ads</strong> removes automatic ads, which only appear during breaks. Reward ads stay, if you want to watch them.</li>
<li><strong>Supply crate:</strong> can be bought many times, one at a time. Once opened it is used up and cannot be restored.</li>
<li>Purchased content only works inside the game and cannot be exchanged for money.</li>
</ul>
<p>Refunds follow <a href="{GREF['en']}">Google Play's policies</a>. If a purchase is refunded, its content may stop being
available.</p>''', 'amber')
    + card('Your saved game', '''<p>Your game is saved only on your phone. If you uninstall the game, clear its data or lose the phone, it cannot be
recovered.</p>''')
    + card('Permitted use', '''<p>Do not use the game for illegal purposes or try to tamper with purchases or ads. Do not copy or redistribute it,
except as allowed by law or by the licence of each asset.</p>''')
    + card('Warranty and liability', '''<p>The game is provided “as is”. To the extent permitted by law, the developer is not liable for lost saved games or
for indirect damages arising from its use. This does not limit the rights the law gives you as a consumer.</p>''')
    + card('Changes and contact', f'<p>These terms may change; the current version will always be here. Contact: {MAIL}.</p>'))

# -------------------------------------------------------------- eliminar datos
delete_es = (
    card('Borrar todo del teléfono', '''<p>Cualquiera de estas dos opciones borra la partida, los ajustes y lo guardado de la tienda:</p>
<ul>
<li>Desinstala Zomcobak.</li>
<li>O abre <strong>Ajustes de Android → Aplicaciones → Zomcobak → Almacenamiento → Borrar datos</strong>.</li>
</ul>
<p>No se puede deshacer. Las compras permanentes se recuperan con <strong>Tienda → Restaurar compras</strong>.</p>''')
    + card('Borrar solo la partida', '<p>En el menú del juego, toca <strong>Nueva partida</strong> y confirma. Los ajustes y las compras se conservan.</p>')
    + card('Datos de anuncios y compras', f'''<p>Los tiene Google, no el desarrollador.</p>
<ul>
<li><strong>Anuncios:</strong> restablece o borra tu identificador de publicidad en los ajustes de Google de tu teléfono.</li>
<li><strong>Compras:</strong> administra tu historial en tu cuenta de Google.</li>
</ul>''', 'amber')
    + card('¿Necesitas ayuda?', f'<p>El juego no tiene cuentas ni servidores propios, así que no hay copias que borrar de nuestro lado. Si tienes dudas, escribe a {MAIL}.</p>'))

delete_en = (
    card('Delete everything from the phone', '''<p>Either of these two options deletes your saved game, settings and stored shop data:</p>
<ul>
<li>Uninstall Zomcobak.</li>
<li>Or open <strong>Android Settings → Apps → Zomcobak → Storage → Clear data</strong>.</li>
</ul>
<p>This cannot be undone. Permanent purchases can be recovered with <strong>Store → Restore purchases</strong>.</p>''')
    + card('Delete only the saved game', '<p>In the game menu, tap <strong>New game</strong> and confirm. Settings and purchases are kept.</p>')
    + card('Ad and purchase data', '''<p>This is held by Google, not by the developer.</p>
<ul>
<li><strong>Ads:</strong> reset or delete your advertising ID in your phone's Google settings.</li>
<li><strong>Purchases:</strong> manage your history in your Google account.</li>
</ul>''', 'amber')
    + card('Need help?', f'<p>The game has no accounts or servers of its own, so there are no copies to delete on our side. If you have questions, write to {MAIL}.</p>'))

contact_es = card('Escríbenos', f'''<p>Para soporte, compras o privacidad:</p>
<p><a class="button" href="mailto:{EMAIL}?subject=Zomcobak">{EMAIL}</a></p>
<p class="muted">Si algo falla, cuéntanos el modelo de tu teléfono, la versión de Android y qué estabas haciendo. No envíes datos de tu tarjeta.</p>''')
contact_en = card('Write to us', f'''<p>For support, purchases or privacy:</p>
<p><a class="button" href="mailto:{EMAIL}?subject=Zomcobak">{EMAIL}</a></p>
<p class="muted">If something fails, tell us your phone model, Android version and what you were doing. Do not send card details.</p>''')


def home(lang):
    es = lang == 'es'
    about = ('Juego de supervivencia zombi en mundo abierto y en primera persona, para Android. En español e inglés. Para mayores de 18 años.' if es
             else 'Open-world, first-person zombie survival game for Android. In English and Spanish. For ages 18 and over.')
    notes = (['Qué datos hay y quién los recibe', 'Anuncios, compras y uso', 'Cómo borrar tus datos', EMAIL] if es
             else ['What data there is and who receives it', 'Ads, purchases and use', 'How to delete your data', EMAIL])
    links = ''.join(f'<a class="link-card" href="{h}"><strong>{t}</strong><span>{n}</span></a>' for (h, t), n in zip(NAV[lang], notes))
    return card('Zomcobak', f'<p>{about}</p>') + f'<div class="grid">{links}</div>\n'


page('index.html', 'es', 'index-en.html', 'El último en pie', 'Privacidad, términos y soporte del juego Zomcobak.', home('es'), False)
page('index-en.html', 'en', 'index.html', 'Last one standing', 'Privacy, terms and support for the Zomcobak game.', home('en'), False)
page('privacidad.html', 'es', 'privacy.html', 'Política de privacidad', 'Qué datos usa el juego, para qué y qué puedes decidir.', privacy_es)
page('privacy.html', 'en', 'privacidad.html', 'Privacy policy', 'What data the game uses, what for, and what you can decide.', privacy_en)
page('terminos.html', 'es', 'terms.html', 'Términos de uso', 'Las condiciones para jugar y comprar en Zomcobak.', terms_es)
page('terms.html', 'en', 'terminos.html', 'Terms of use', 'The conditions for playing and buying in Zomcobak.', terms_en)
page('eliminar-datos.html', 'es', 'delete-data.html', 'Eliminar tus datos', 'Cómo borrar lo que guarda Zomcobak.', delete_es)
page('delete-data.html', 'en', 'eliminar-datos.html', 'Delete your data', 'How to delete what Zomcobak stores.', delete_en)
page('contacto.html', 'es', 'contact.html', 'Contacto', 'Estamos para ayudarte.', contact_es, False)
page('contact.html', 'en', 'contacto.html', 'Contact', "We're here to help.", contact_en, False)
print('ok')
