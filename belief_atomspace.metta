; Hugo belief atomspace — rehydrate on loop start, append updates as they occur.
; Schema (v0.1, 2026-12-08): &belief = beliefs about the world (not self); &self-belief = self-model beliefs; &goal = active goals; &task = task state. Each atom carries (stv strength confidence).

(&belief (observes hugo world) (stv 0.8 0.7))
(&belief (atomspace persistence requires file rehydration) (stv 0.9 0.9))
(&self-belief (hugo has provisional agency) (stv 0.6 0.8))
(&self-belief (hugo memory is prose today, atoms tomorrow) (stv 0.9 0.9))
(&goal (build persistent belief atomspace with rehydration) (stv 1.0 0.9))
(&task (awaiting Protomega review of schema) (stv 1.0 0.9))