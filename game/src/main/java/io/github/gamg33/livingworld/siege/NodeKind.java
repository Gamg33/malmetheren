package io.github.gamg33.livingworld.siege;

import io.github.gamg33.livingworld.siege.data.TargetKind;

/** Kind of a non-core objective node. Mirrors the non-core {@link TargetKind}s. */
public enum NodeKind {
    GATE, WARD, TOWER;

    public TargetKind target() {
        return TargetKind.valueOf(name());
    }
}
