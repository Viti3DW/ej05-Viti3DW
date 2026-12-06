[← Índice](../README.md) · [Siguiente: datos →](01-datos.md)

# Bloque 2 · Análisis: lo pedido en el ejercicio (P1 a P4)

> _Aquí se ve **cómo** llegas a tus conclusiones: de los datos del INE al ranking de comunidades._

**Figura 1. Cómo fluyen los datos desde las cuatro estadísticas del INE hasta la recomendación.**

```mermaid
flowchart LR
    A["Población<br/>(ECP)"] --> E["Cruce por<br/>comunidad"]
    B["Gasto de los hogares<br/>(EPF)"] --> E
    C["Renta<br/>(ECV)"] --> E
    D["Empresas<br/>(DIRCE)"] --> E
    E --> F["Índice de<br/>atractivo"]
    F --> G["Ranking y<br/>recomendación"]
```

> **Obligatorio:** sustituye este diagrama por el **tuyo** (o amplíalo) con tus criterios y tus pesos.

| Paso | Documento | Pregunta |
|---|---|---|
| 1 | [`01-datos.md`](01-datos.md) | Qué tablas, qué selección, qué limpieza |
| 2 | [`02-publico-y-producto.md`](02-publico-y-producto.md) | **P2** ¿a quién? y **P3** ¿qué vender? |
| 3 | [`03-cruce-por-comunidad.md`](03-cruce-por-comunidad.md) | **P1** ¿dónde? y **P4** ¿con quién compites? |
| 4 | [`04-sensibilidad.md`](04-sensibilidad.md) | ¿Cuánto depende el ranking de los pesos? |
| 5 | [`05-dinamicas-y-graficos.md`](05-dinamicas-y-graficos.md) | Tablas dinámicas y gráficos |
