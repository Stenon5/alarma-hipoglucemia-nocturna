# Hovorka et al. 2004, modelo de glucosa e insulina (el repo no da el título exacto)

| Campo | Valor |
| --- | --- |
| Id | hovorka-2004 |
| Autores u organización | Hovorka y otros (el repo no lista los demás) |
| Año y medio | 2004, el repo no dice la revista |
| Enlace | No aparece en el repo |
| Consultada | No consultada. Los datos salen del repo, revisado el 2026-12-03 |
| Licencia | No se sabe |
| Derechos | No evaluados. No se copia texto |
| Texto íntegro | Pendiente. El autor del repo no pudo abrirlo: el sitio bloquea el acceso automático (`simulacion/parametros.yaml:15-16`) |
| Tipo de respaldo | C |
| Qué se leyó | Un resumen de otra fuente: la tabla de un preprint, ver [arxiv-2609-31259](../arxiv-2609-31259/ficha.md) |

## Qué usa el repo

- **Cifra.** Los valores de k12, ka1, ka2, ka3, SIT, SID, SIE, EGP0, F01, VG, VI, ke y tmaxI de la sección fisiología (`simulacion/parametros.yaml:19-31`). Cada uno lleva la marca «fuente secundaria».
- **Plantilla.** La forma del modelo, 2 compartimentos de glucosa, 2 depósitos de insulina y 3 efectos de la insulina (`simulacion/src/alarma_nocturna/fisiologia.py:1-15`, `simulacion/docs/decisiones.md:12`).

## Límites

- El repo cambió de un modelo de Bergman a este porque el primero hacía crecer la glucosa sin límite (`simulacion/docs/decisiones.md:12`).
- El peso de 70 kg y otros valores son supuestos del trabajo, no del modelo original (`simulacion/parametros.yaml:18`).

## Sin verificar

- Todos los valores, contra el artículo original. Solo se contrastaron con un preprint que los reproduce.
