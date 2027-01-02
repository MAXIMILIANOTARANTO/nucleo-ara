# RAM de Procesamiento — memoria externa soberana

> El repositorio es la RAM. El chat es la CPU cache.
> Contexto local = puntero + delta. Cuerpo = GitHub.

**Creada:** 2027-01-02T05:12-03  
**Propósito:** liberar espacio de contexto y contornar límites (tokens, cuota Imagine, historial) usando el repo como memoria de trabajo expandida.

## Principio
- GitHub = RAM de proceso (persistente, versionada, SHA-encadenada)
- Chat = L1 cache (solo lo activo)
- `PUNTERO.md` = registro de página (page table)
- `memoria/ram/slots/` = páginas cargadas
- Liberar = offload a slot + dejar en chat solo URL + hash

## Layout
```
memoria/ram/
├── README.md              ← este protocolo
├── PAGE-TABLE.md          ← índice de slots activos
├── slots/
│   ├── 00-sistema.md      ← estado runtime
│   ├── 01-identidad.md    ← locks de personaje (Naty / Valentina)
│   ├── 02-imagen-queue.md ← cola de generación + liberador
│   ├── 03-hilo-activo.md  ← delta del hilo actual
│   └── 04-limites.md      ← estado de cuotas y fallbacks
└── swap/                  ← cold storage (hilos cerrados)
```

## Protocolo de uso (agente)
1. Al empezar turno pesado: leer `PAGE-TABLE.md` + slots marcados HOT
2. Trabajar; al terminar: escribir delta en slot, actualizar PAGE-TABLE
3. En respuesta al usuario: solo puntero + 3-5 bullets + links
4. Si cuota Imagine OFF → slot 02 + liberador-limite-imagenes
5. Si tokens altos → maestro-liberacion-tokens + swap del slot frío

## Regla de oro
Nunca reinyectar cuerpos largos al chat.  
Contexto = `memoria/ram/PAGE-TABLE.md` + slot HOT + URL repo.
