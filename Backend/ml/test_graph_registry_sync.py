"""Offline consistency tests for the Neo4j graph definition."""
from ml.build_graph import REGULATIONS, RELATIONSHIPS
from ml.regulation_registry import REGULATIONS as REGISTRY, RELATIONSHIPS as REGISTRY_RELATIONSHIPS


def test_graph_nodes_match_canonical_registry():
    graph_by_id = {item["id"]: item for item in REGULATIONS}
    registry_by_id = {item.id: item for item in REGISTRY}
    assert set(graph_by_id) == set(registry_by_id)
    for reg_id, source in registry_by_id.items():
        node = graph_by_id[reg_id]
        assert node["name"] == source.name
        assert node["year"] == source.year
        assert node["family"] == source.family
        assert node["scope"] == source.scope
        assert node["phased"] is source.phased
        assert node["effective_from"] == (
            source.effective_from.isoformat() if source.effective_from else None
        )


def test_graph_supersession_edges_match_canonical_registry():
    assert set(RELATIONSHIPS) == set(REGISTRY_RELATIONSHIPS)
    assert ("rbi_kyc_2025", "SUPERSEDES", "rbi_kyc_2016") in RELATIONSHIPS
    assert ("rbi_fraud_2026", "SUPERSEDES", "rbi_fraud_2024") in RELATIONSHIPS


def test_every_graph_relationship_references_known_nodes():
    node_ids = {item["id"] for item in REGULATIONS}
    assert all(source in node_ids and target in node_ids
               for source, _, target in RELATIONSHIPS)


def test_vectorstore_rejects_ambiguous_source_without_regulation_id():
    from ml.build_vectorstore import prepare_chunks

    chunks = [{
        "text": "Example KYC text",
        "source": "Rbi Kyc Master Direction",
        "section": "chunk_10",
    }]
    try:
        prepare_chunks(chunks)
    except ValueError as exc:
        assert "ambiguous ID" in str(exc)
    else:
        raise AssertionError("Ambiguous RBI KYC source must not be assigned a guessed ID")


def test_vectorstore_maps_only_exact_known_source_labels():
    from ml.build_vectorstore import prepare_chunks

    chunks = [{
        "text": "Example KYC text",
        "source": "Rbi Kyc 2025",
        "section": "chunk_10",
    }]
    prepared = prepare_chunks(chunks)
    assert prepared[0]["regulation_id"] == "rbi_kyc_2025"


def test_vectorstore_rejects_ids_outside_canonical_registry():
    from ml.build_vectorstore import prepare_chunks

    chunks = [{
        "text": "Example KYC text",
        "source": "Rbi Kyc 2025",
        "regulation_id": "rbi_kyc_unknown",
        "section": "chunk_10",
    }]
    try:
        prepare_chunks(chunks)
    except ValueError as exc:
        assert "not in canonical registry" in str(exc)
    else:
        raise AssertionError("Unknown regulation IDs must be rejected")


def test_vectorstore_maps_uploaded_rbi_master_direction_to_2016():
    from ml.build_vectorstore import prepare_chunks

    chunks = [{
        "text": "RBI Master Direction - KYC text amended through August 2025",
        "source": "Rbi Kyc Master Direction",
        "section": "chunk_69",
    }]
    prepared = prepare_chunks(chunks)
    assert prepared[0]["regulation_id"] == "rbi_kyc_2016"
