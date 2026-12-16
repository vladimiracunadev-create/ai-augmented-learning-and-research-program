# Proyectos de cierre

[← Inicio](../README.md) · [Índice de clases](../curriculum/INDEX.md) · [Empezar por el Proyecto A →](etapa-a.md)

## Qué son

Seis trabajos prácticos, uno al final de cada etapa del programa. Las clases te enseñan una habilidad a la vez; cada proyecto te pide juntar varias y producir algo que puedas mostrar. Si haces los seis, terminas con un **portafolio de investigación**: evidencia de cómo estudias, preguntas, analizas, escribes y corriges.

Todos se pueden hacer a solas, con herramientas gratuitas y sin recoger datos personales de terceros. Cada uno trae pasos, plantilla, un ejemplo ficticio a medio resolver, lista de comprobación, rúbrica y una ruta alternativa si te faltan datos o equipo.

Completarlos no otorga grados, créditos ni certificaciones, y no equivale a una revisión por pares.

## Los seis proyectos

| Proyecto | Etapa | Horas orientativas | Qué entregas |
|---|---|---:|---|
| [A · Mi sistema de estudio, puesto a prueba](etapa-a.md) | A · Aprender (01–03) | 12 | Plan de estudio, tres mediciones sin ayuda y una nota de cierre |
| [B · Mi primer estudio pequeño](etapa-b.md) | B · Investigar (04–09) | 35 | Protocolo, fuentes comprobadas, datos, análisis e informe |
| [C · Un manuscrito que resiste una auditoría](etapa-c.md) | C · Integrar (10–16) | 30 | Trabajo escrito, tabla de evidencia, ficha ética y respuesta a una revisión |
| [D · Mi mapa de rutas como investigador](etapa-d.md) | D · Ubicarse (17–19) | 12 | Comparación de tres caminos, presupuesto y plan de doce meses |
| [E · Un paquete de envío, listo y sin enviar](etapa-e.md) | E · Publicar (20–25) | 30 | Comparación de canales, manuscrito adaptado, carta y simulacro de revisión |
| [F · Mi investigación, reproducible y defendida](etapa-f.md) | F · Proyectarse (26–30) | 40 | Auditoría, paquete reproducible, defensa y ruta de evolución |

En total, unas **159 horas**. Son estimaciones para planificar, no mediciones con estudiantes, y no incluyen las esperas (por ejemplo, los 14 días antes de la medición diferida del Proyecto A).

## Cómo se encadenan

Cada proyecto aprovecha lo que entregaste antes. Las flechas continuas son la línea principal; las punteadas, material de apoyo.

```mermaid
flowchart TD
    A["A · Sistema de estudio<br/>bitácora y tema"] --> B["B · Primer estudio<br/>datos, análisis e informe"]
    B --> C["C · Manuscrito<br/>texto auditado"]
    C --> D["D · Mapa de rutas<br/>plan de doce meses"]
    D --> E["E · Paquete de envío<br/>manuscrito adaptado"]
    E --> F["F · Expediente final<br/>reproducible y defendido"]
    C -.->|manuscrito revisado| E
    B -.->|datos y análisis| F
    D -.->|plan que se revisa| F
    F --> P["Portafolio"]
```

La cadena es recomendable, pero **no obligatoria**: en «Antes de empezar» cada proyecto explica con qué material puedes arrancar si no hiciste el anterior.

## Cómo armar el portafolio

1. **Crea una carpeta `portafolio/` fuera de tu copia de este repositorio**, para no mezclar tu trabajo con el material del curso. Dentro, una subcarpeta por proyecto:

   ```text
   portafolio/
   ├── README.md
   ├── a-sistema-de-estudio/
   ├── b-primer-estudio/
   ├── c-manuscrito/
   ├── d-mapa-de-rutas/
   ├── e-paquete-de-envio/
   └── f-expediente-final/
   ```

2. **Guarda versiones con fecha.** No sobrescribas el protocolo ni el primer borrador: la distancia entre la primera versión y la última es parte de la evidencia.
3. **Escribe la portada.** Puedes copiar esta:

   ```markdown
   # Portafolio de investigación · <nombre o seudónimo>

   Línea de interés: <una frase>
   Última actualización: <fecha>

   | Pieza | Pregunta que responde | Qué demuestra | Límite principal | Enlace |
   |---|---|---|---|---|
   | Sistema de estudio | | | | |
   | Primer estudio | | | | |
   | Manuscrito | | | | |
   | Mapa de rutas | | | | |
   | Paquete de envío | | | | |
   | Expediente final | | | | |

   Uso de IA: <en qué me asistió y cómo lo verifiqué>
   Estado: trabajos de formación, sin revisión por pares salvo que se indique.
   ```

4. **Separa lo privado de lo que muestras.** Antes de compartir, quita datos personales, información económica, manuscritos que quieras enviar más adelante, material con derechos ajenos y cualquier credencial. Si usas Git, revisa también el historial.
5. **Deja los errores corregidos a la vista.** Una nota que diga «esta cifra estaba mal, así la encontré y así la arreglé» muestra más criterio que un trabajo sin marcas.
6. **Decide dónde vive.** Puede quedarse en tu computador, en un PDF o en un repositorio público. Publicarlo es opcional. Para orientar la selección de piezas, mira la clase [B22C02 · Portafolio, contribuciones y trayectoria](../curriculum/22-identidad-reputacion-y-trayectoria-cientifica/B22C02-portafolio-contribuciones-y-trayectoria.md).

---

[← Inicio](../README.md) · [Índice de clases](../curriculum/INDEX.md) · [Empezar por el Proyecto A →](etapa-a.md)
