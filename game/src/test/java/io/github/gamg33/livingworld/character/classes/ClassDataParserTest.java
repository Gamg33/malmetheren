package io.github.gamg33.livingworld.character.classes;

import org.junit.jupiter.api.Test;

import java.io.StringReader;

import static org.junit.jupiter.api.Assertions.*;

class ClassDataParserTest {
    private static ClassDataException parseFails(String json) {
        return assertThrows(ClassDataException.class,
                () -> ClassDataParser.parseClass(ClassDataParser.read(new StringReader(json), "t.json"), "t.json"));
    }

    @Test
    void rejectsUnknownSchemaVersion() {
        assertTrue(parseFails("{\"schema_version\": 2}").getMessage().contains("unsupported schema_version 2"));
    }

    @Test
    void reportsMissingFieldsByName() {
        assertTrue(parseFails("{\"schema_version\": 1, \"id\": \"x\"}").getMessage().contains("missing 'base_stats'"));
    }

    @Test
    void rejectsInvalidJson() {
        assertTrue(parseFails("{not json").getMessage().contains("invalid JSON"));
    }

    @Test
    void rejectsUnknownSlotAndAxis() {
        String base = "{\"schema_version\":1,\"id\":\"x\",\"name\":\"X\",\"resource\":\"mana\",\"attributes\":[],"
                + "\"base_stats\":{\"max_mana\":100},\"scroll_schools\":[],\"specializations\":[],\"abilities\":[%s]}";
        String badSlot = "{\"id\":\"a\",\"name\":\"A\",\"slot\":\"ultimate\",\"unlock_level\":1,\"engine\":\"livingworld\",\"budget\":{}}";
        assertTrue(parseFails(String.format(base, badSlot)).getMessage().contains("unknown slot 'ultimate'"));
        String badAxis = "{\"id\":\"a\",\"name\":\"A\",\"slot\":\"basic\",\"unlock_level\":1,\"engine\":\"livingworld\",\"budget\":{\"luck\":2}}";
        assertTrue(parseFails(String.format(base, badAxis)).getMessage().contains("unknown axis 'luck'"));
    }
}
