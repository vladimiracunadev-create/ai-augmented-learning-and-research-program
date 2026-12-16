# Laboratorio autónomo local

No instala servicios de pago ni llama modelos remotos. Ejecuta desde la raíz:

```bash
python run.py paper-init "Piloto sintético de aprendizaje asistido" --out work/paper
python run.py report datasets/synthetic_learning.csv
python run.py paper-audit work/paper/claims.csv
python run.py paper-checklist work/paper/checklist.json
python run.py paper-budget --input-tokens 200000 --output-tokens 50000 --input-rate 2 --output-rate 8 --other-cost 0
python run.py paper-metrics 12 8 4 3 1
python run.py paper-manifest work/paper
python run.py paper-verify work/paper
```

Las tarifas son hipotéticas, por millón de tokens, en moneda consistente. El primer audit y checklist deben detectar pendientes. Los CSV de afirmaciones contienen una fila por afirmación, fuente, localizador, estado y nota de revisión. Un resultado completo solo indica que el registro declara estar completo; comprueba personalmente las fuentes.

## Ejercicio integrador
- Copia datasets/synthetic_learning.csv al expediente, guarda el informe JSON y completa protocolo y manuscrito. Afirma explícitamente que los datos son inventados.
- Registra una fuente real en claims.csv; abre el documento y coteja la afirmación antes de declarar verified.
- Completa listas de integridad, ética, autoría y revisión humana. Puedes documentar "no aplica" con explicación verificada cuando corresponda.
- Genera el manifiesto solo después de congelar la versión. Cambia una copia de un archivo y verifica detección. No elimines el manifiesto anterior para ocultar cambios; crea nueva versión y conserva el historial.
- Este laboratorio no concede revisión ética ni certificación científica. Nunca envía resultados a plataformas.
