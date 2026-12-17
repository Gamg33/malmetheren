package io.github.gamg33.livingworld.character.classes;

/**
 * Our own mirror of Iron's {@code CastSource} so the gate stays pure logic. The adapter maps 1:1
 * (verified names at Iron's 1.21 @ c636928: SPELLBOOK, SCROLL, SWORD, MOB, COMMAND, NONE).
 */
public enum CastSourceKind {
    SPELLBOOK, SCROLL, SWORD, MOB, COMMAND, NONE
}
