package io.github.gamg33.livingworld.siege.data;

/**
 * Objective kinds a siege enemy may damage. Enemies never damage player blocks, storage or terrain:
 * only the virtual HP of these pre-authorised objective nodes.
 */
public enum TargetKind {
    /** The town core / ward pedestal. Reaching 0 HP loses the siege. */
    CORE,
    /** Gates the town marked as siege objectives. */
    GATE,
    /** Ward pylons and other marked defence nodes. */
    WARD,
    /** Marked towers and defence emplacements. */
    TOWER;
}
