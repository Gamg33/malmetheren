package io.github.gamg33.livingworld.siege.data;

/** Thrown when siege definition data is malformed or references something that does not exist. */
public final class SiegeDataException extends RuntimeException {
    public SiegeDataException(String message) {
        super(message);
    }
}
