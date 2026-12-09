# Utilidades

21 herramientas web gratuitas, sin registro, en 5 secciones. Web: https://kiravsl2018.github.io/utilidades/

- **Productividad y día a día:** Mi Día, Pomodoro, Contador de palabras, Generador de contraseñas, Calculadora de fechas
- **Dinero y finanzas:** Gastos del mes, Dividir gastos, Porcentajes e IVA, Cuota de préstamo, Horas de Vida, Suscripcionómetro
- **Salud y bienestar:** Rachas de hábitos, Calculadora de sueño, Respira
- **Casa y cocina:** Lista de la compra, Ajustar recetas, Planta Perfecta
- **Ocio y planes:** Amigo invisible, Ruleta de decisiones, Ruleta de Escapadas, Nombres con Huella

## Cómo se edita
Las herramientas nuevas se generan desde `_build/` (`tools_*.py` + `build.py`), que también crea la portada, `sitemap.xml`, `robots.txt` y `manifest.webmanifest`:

    PYTHONUTF8=1 python _build/build.py

Las 5 primeras (horas-de-vida, suscripcionometro, planta-perfecta, ruleta-escapadas, nombres-con-huella) tienen diseño propio y se editan a mano.

## Pendiente para monetizar
- Códigos de afiliado: botones con `data-affiliate` (ahora `href="#"`).
- Google AdSense en los bloques `.ad` + aviso de cookies.
