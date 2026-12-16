# Arquitectura

```text
curriculum + sources -> diagnóstico -> plan -> aprendizaje
                            |                    |
                       investigador humano <-> perfiles IA
                            |                    |
                 evidencias + protocolos -> evaluación
                            |
                   revisión externa -> publicación
                            |
                         integración
```

CLI Python sin paquetes externos: catálogo JSON, búsqueda por términos, exportación JSONL, cálculo de rúbrica, análisis descriptivo y preparación de expedientes manuales. La carpeta `work/` es local y excluida de Git. Las clases mantienen identificadores estables.

Tareas de implementación inicial contempladas en el prompt maestro: adaptadores Ollama y proveedores externos, políticas de permisos, colas de tareas, RAG con citas y base vectorial. Otras tareas del alcance inicial, cuando aporten valor formativo: plataforma web, revisión colaborativa, métricas longitudinales y auditoría de accesibilidad. No implementar llamadas remotas sin consentimiento, límites de gasto y pruebas.

El módulo papers.py prepara expedientes, audita registros declarados, calcula costo y citas, verifica hashes y condiciones de checklist; no llama APIs ni publica. Los perfiles editoriales y revisores adicionales se utilizan manualmente.
