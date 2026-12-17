package io.github.gamg33.livingworld.character.classes;

import java.util.Map;
import java.util.Optional;

/** Snapshot of Iron's spell defaults; see {@link IronsSpellInfo}. */
public record IronsSpellCatalog(String sourceCommit, String modVersion, Map<String, IronsSpellInfo> spells) {
    public IronsSpellCatalog {
        spells = Map.copyOf(spells);
    }

    public Optional<IronsSpellInfo> get(String id) {
        return Optional.ofNullable(spells.get(id));
    }
}
