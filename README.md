# Zomcobak: privacidad, términos y soporte

Sitio (español e inglés) del juego **Zomcobak**, paquete `com.zomcobak.juego`.

| Página | Español | English |
|---|---|---|
| Inicio | `index.html` | `index-en.html` |
| Privacidad | `privacidad.html` | `privacy.html` |
| Términos | `terminos.html` | `terms.html` |
| Eliminar datos | `eliminar-datos.html` | `delete-data.html` |
| Contacto | `contacto.html` | `contact.html` |

## Para Play Console

- **Política de privacidad:** `https://droipe2030.github.io/zomcobak-privacidad/privacidad.html`
- **Sitio web:** `https://droipe2030.github.io` (exacto, sin carpeta: ahí busca AdMob el `app-ads.txt`)
- **Correo:** `codezun@gmail.com`

`app-ads.txt` no va aquí: AdMob solo lo lee en la raíz del dominio, que es el repositorio
`droipe2030.github.io`. El que ya está sirve para todas las apps de la misma cuenta de AdMob.

## Editar

Los textos están en `tool/build_site.py`. Después de cambiarlos, y también la fecha:
`python3 tool/build_site.py .`
