[← Índice](../README.md) · [Siguiente: comprobaciones →](comprobaciones.md)

# Bloque 4 · Verificación: los datos son correctos

> _Esto es lo que demuestra que tus cifras se pueden creer._

**Figura 1. Las capas de verificación, desde el dato del INE hasta la cifra del informe.**

```mermaid
flowchart LR
    A["Dato en la web<br/>del INE"] --> B["Fichero<br/>descargado"]
    B --> C["Tabla en<br/>el libro"]
    C --> D["Fórmulas y<br/>dinámicas"]
    D --> E["Cifra del<br/>informe"]
    A -.->|"contraste de<br/>tres cifras"| C
    D -.->|"comprobaciones<br/>con fórmula"| E
```

> **Obligatorio:** adapta el diagrama a lo que **tú** has comprobado.

| Documento | Contenido |
|---|---|
| [`comprobaciones.md`](comprobaciones.md) | Las ocho comprobaciones con fórmula y su resultado |
| [`contraste-ine.md`](contraste-ine.md) | Tres cifras (como mínimo) contrastadas con la web del INE |
| [`fuentes.md`](fuentes.md) | Todas las fuentes, con enlace, fecha y tipo |

## Resultado

_Una frase: qué has comprobado, qué ha salido bien y qué no has podido comprobar._
