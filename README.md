# Universal Finder Bot

Bot de Telegram con búsqueda web/multimedia, comandos, modo inline y estadísticas básicas.

## Instalación
1. Crea un bot con @BotFather y copia el token.
2. En Render crea un Web Service desde este repositorio.
3. Configura la variable `BOT_TOKEN`.
4. Opcional: `ADMIN_IDS` con IDs numéricos separados por comas.
5. Deploy.

## Comandos
- `/start`
- `/search consulta`
- `/web consulta`
- `/video consulta`
- `/image consulta`
- `/music consulta`
- `/stats` (administradores)

## Modo inline
En BotFather activa Inline Mode (`/setinline`). Después escribe `@NombreDelBot consulta` en cualquier chat.

## Nota sobre las fuentes
Las búsquedas dependen del servicio DDGS y de sus fuentes disponibles; los proveedores pueden limitar o cambiar sus resultados. Este proyecto no accede de forma universal a mensajes privados ni a todo el contenido de Telegram. Para búsquedas avanzadas de canales/publicaciones se deberá añadir un proveedor o una integración MTProto legal y segura.

## Render
Usa `render.yaml` como referencia. Configura el token como variable secreta en Render, no lo publiques en GitHub.
