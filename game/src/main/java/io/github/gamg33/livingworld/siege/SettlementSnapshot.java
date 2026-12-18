package io.github.gamg33.livingworld.siege;

import java.util.List;
import java.util.Set;
import java.util.UUID;

/**
 * What the siege core needs to know about a settlement, captured by the server adapter (later: the settlement
 * service) without block scanning. Pure data so launch checks can be unit tested.
 *
 * @param members             all members (any role)
 * @param onlineDefenders     members online and inside the settlement claim right now
 * @param hasCoreAnchor       town core / ward pedestal block present and loaded
 * @param spawnAnchorsOutside number of registered spawn anchors that lie outside the claim perimeter
 * @param routeOk             a walkable route from at least one anchor to the core was verified
 * @param objectiveNodes      marked gates / wards / towers with their max virtual HP
 */
public record SettlementSnapshot(UUID settlementId, int tier, Set<UUID> members, Set<UUID> onlineDefenders,
                                 boolean hasCoreAnchor, int spawnAnchorsOutside, boolean routeOk,
                                 List<Node> objectiveNodes) {
    public SettlementSnapshot {
        members = Set.copyOf(members);
        onlineDefenders = Set.copyOf(onlineDefenders);
        objectiveNodes = List.copyOf(objectiveNodes);
    }

    public record Node(String id, NodeKind kind, int maxHp) {
    }
}
