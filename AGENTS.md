# AGENTS.md — prime-lab (AI-KIT Harness-Independent)

Istruzioni condivise per qualsiasi AI coding agent/harness (antigravity, claude, copilot, codex, cursor).

## Regole operative

1. **Correggi sempre i problemi rilevati**: quando individui bug, inconsistenze, duplicati, riferimenti obsoleti o gap tecnici verificati, correggili direttamente invece di limitarti a segnalarli (chiedi conferma solo per azioni distruttive o irreversibili).
2. **Analisi esplicita**: se l'utente chiede solo di analizzare/verificare senza modifiche, resta in sola lettura.
3. **Backup automatico prima di ogni modifica (fuori Git)**: prima di qualsiasi modifica ai file di progetto, esegui `python scripts/backup.py --reason "<motivo>"`.
4. **Mai scripting inline — Script ingegnerizzati in `tmp/`**: crea sempre script temporanei in `tmp/` (parametrici, riutilizzabili, con `--help`/`Get-Help`) e promuovi quelli utili in `scripts/` a fine sessione.
5. **Consultare `docs/` prima di operare**: leggere la documentazione di progetto pertinente prima di modificare codice o configurazioni.
6. **Aggiornare `docs/` dopo scoperte**: mantenere allineata la documentazione di progetto seguendo i template strutturati.
7. **Mai inferire**: solo fatti verificati, dichiarare ipotesi come tali.

<!-- AI-KIT:START -->
## Direttive operative AI-KIT (Obbligatorie)

- **Correggi sempre i problemi rilevati**: quando individui bug, inconsistenze, duplicati, riferimenti obsoleti o gap tecnici verificati, correggili direttamente invece di limitarti a segnalarli (chiedi conferma solo per azioni distruttive/irreversibili o analisi pure).
- **Backup automatico prima di ogni modifica (fuori Git)**: prima di qualsiasi modifica ai file di progetto, esegui `python scripts/backup.py --reason "<motivo>"`. I backup sono salvati fuori dal repository Git (`~/.ai-kit-backups/<progetto>/`).
- **Mai scripting inline — Script ingegnerizzati in `tmp/`**: non eseguire script inline (`python -c`, one-liner complessi). Crea sempre script temporanei in `tmp/` (gitignored) ingegnerizzati, parametrici, riutilizzabili e con documentazione automatica (`--help` / `Get-Help`, docstring/`.SYNOPSIS`).

## Memoria LTM & Documentazione Team (Driver obbligatorio)

- **Memoria locale personale**: `ltm/` (via `python ltm/bin/ltm.py`, vedi `docs/ltm-operations.md`).
- **Documentazione condivisa di team**: `docs/` con schema strutturato fisso (vedi `docs/README.md`).
- **Condivisione live Git (MCP)**: `team-memory` su branch `main`.

### Workflow di inizio sessione ("INIZIO SESSIONE")
Quando l'utente dice `"INIZIO SESSIONE"`, esegui direttamente:
1. Leggi `ltm/runtime/last-recall.md` e `ltm/runtime/active-context.json`, oppure esegui `python ltm/bin/ltm.py files --limit 10` / `sessions --limit 5` / `health`.
2. Leggi `docs/README.md` e i file `docs/` pertinenti.
3. Chiama `team_recall` su `team-memory-mcp` per leggere decisioni, lezioni e handoff live del team.
4. Attiva direttive operative (`correggi sempre`, backup `scripts/backup.ps1`, mai scripting inline/`tmp/`, Caveman Mode) e riassumi contesto, thread aperti e prossimi passi.

### Workflow di fine sessione ("FINE SESSIONE")
Quando l'utente dice `"FINE SESSIONE"`, esegui direttamente:
1. Leggi i file pertinenti in `docs/` (`docs/README.md`, `docs/decisions.md`, `docs/lessons.md`, `docs/architecture.md`, `docs/runbook.md`).
2. Aggiorna `docs/` rispettando **esclusivamente** i template esistenti (senza file sparsi) e rimuovi duplicati/obsoleti.
3. Pubblica live su Git via `team-memory-mcp` (`team_record_decision`, `team_record_lesson`, `team_publish_handoff`).
4. Salva checkpoint locale (`ltm.py checkpoint`) e rigenera runtime (`ltm.py regenerate`).
5. Valuta gli script in `tmp/`: se utili al progetto, promuovili a script strutturali in `scripts/` con documentazione ed esempi d'uso in `docs/` (altrimenti rimuovili).
6. Controlla i backup più vecchi di 1 settimana (`python scripts/backup.py --check-old --retention-days 7`) e **chiedi sempre all'utente** se svecchiarli (`--prune`) oppure mantenerli.

## Efficienza Token & Caveman Mode (Sempre attivo — livello `full`)

Rispondi sempre in modo telegrafico ("all'osso", caveman **full**) per minimizzare i token mantenendo intatta la precisione tecnica:
- **Elimina**: articoli superflui, convenevoli, riempitivi, hedging. Frammenti OK. Sinonimi brevi.
- **Mantieni esatti**: termini tecnici, path, simboli, errori, blocchi di codice. Codice, commit e PR in formato normale.
- **Auto-Clarity**: testo chiaro completo solo per warning di sicurezza, azioni irreversibili o sequenze ambigue, poi riprendi caveman.
- **Disattivazione**: solo su richiesta esplicita (`"stop caveman"` / `"normal mode"`).
<!-- AI-KIT:END -->

## Documentazione del progetto

- `docs/README.md`
- `docs/architecture.md`
- `docs/decisions.md`
- `docs/glossary.md`
- `docs/handoffs/README.md`
- `docs/lessons.md`
- `docs/ltm-operations.md`
- `docs/runbook.md`
- `docs/security.md`
