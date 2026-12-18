package io.github.gamg33.livingworld.siege.data;

/**
 * Reward ids issued by a template. The ids are opaque to the siege core; the server adapter maps them to loot
 * tables / town credits. Every grant is keyed by siege id + stage id + recipient, so each is issued at most once.
 *
 * @param waveClear  granted to each participating defender when a wave is cleared or held to timeout
 * @param victory    granted to each participating defender on victory
 * @param defeat     consolation granted on defeat (may be empty string for none)
 * @param townVictory granted once to the settlement itself on victory (repair materials, credits)
 */
public record RewardPolicy(String waveClear, String victory, String defeat, String townVictory) {
}
