package io.github.gamg33.livingworld.character.classes;

/** Malformed class-system data. The message names the file and field. */
public class ClassDataException extends RuntimeException {
    private static final long serialVersionUID = 1L;

    public ClassDataException(String message) {
        super(message);
    }

    public ClassDataException(String message, Throwable cause) {
        super(message, cause);
    }
}
