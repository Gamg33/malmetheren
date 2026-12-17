package io.github.gamg33.livingworld.core.diagnostics;

import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Map;

import static io.github.gamg33.livingworld.core.diagnostics.DiagnosticsReport.ModStatus.*;
import static org.junit.jupiter.api.Assertions.*;

class DiagnosticsReportTest {
    private static final DiagnosticsReport.Environment ENV =
            new DiagnosticsReport.Environment("0.1.0", "1.21.1", "21.1.268", "21", "DEDICATED_SERVER", 25.0);

    @Test
    void classifiesEachStatus() {
        var pinned = new RequiredMod("create", "Create", "6.0.10");
        var unpinned = new RequiredMod("sable", "Sable", null);
        assertEquals(MISSING, DiagnosticsReport.classify(pinned, null));
        assertEquals(OK, DiagnosticsReport.classify(pinned, "6.0.10"));
        assertEquals(VERSION_MISMATCH, DiagnosticsReport.classify(pinned, "6.0.9"));
        assertEquals(UNVERIFIED, DiagnosticsReport.classify(unpinned, "2.0.4"));
    }

    @Test
    void healthyOnlyWhenAllPinnedAndMatching() {
        var required = List.of(new RequiredMod("create", "Create", "6.0.10"));
        assertTrue(DiagnosticsReport.build(ENV, required, Map.of("create", "6.0.10")).healthy());
        assertFalse(DiagnosticsReport.build(ENV, required, Map.of()).healthy());
        var unverified = List.of(new RequiredMod("sable", "Sable", null));
        assertFalse(DiagnosticsReport.build(ENV, unverified, Map.of("sable", "2.0.4")).healthy());
    }

    @Test
    void rendersHeaderTickAndOverallLines() {
        var report = DiagnosticsReport.build(ENV, RequiredMod.BASELINE, Map.of());
        List<String> lines = report.lines();
        assertTrue(lines.get(0).startsWith("Living World 0.1.0 | MC 1.21.1"));
        assertEquals("Tick: 25.00 ms mean, 20.0 TPS", lines.get(1));
        assertEquals(RequiredMod.BASELINE.size() + 3, lines.size());
        assertEquals("Overall: NOT HEALTHY", lines.get(lines.size() - 1));
    }

    @Test
    void tpsIsCappedAtTwentyAndDropsWhenSlow() {
        var slow = new DiagnosticsReport.Environment("0.1.0", "1.21.1", "21.1.268", "21", "x", 100.0);
        assertEquals("Tick: 100.00 ms mean, 10.0 TPS",
                DiagnosticsReport.build(slow, List.of(), Map.of()).lines().get(1));
    }
}
