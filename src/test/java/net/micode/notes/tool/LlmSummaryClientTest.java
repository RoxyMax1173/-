package net.micode.notes.tool;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

public class LlmSummaryClientTest {
    @Test
    public void buildPromptContainsOriginalText() {
        String prompt = LlmSummaryClient.buildPrompt("today report");
        assertTrue(prompt.contains("today report"));
        assertTrue(prompt.length() > "today report".length());
    }

    @Test
    public void buildPromptKeepsLineBreaks() {
        String prompt = LlmSummaryClient.buildPrompt("A\nB");
        assertEquals("A\nB", prompt.substring(prompt.indexOf('\n') + 1));
    }
}
