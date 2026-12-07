# ============================================================
# FILE: ml/build_graph.py
# ============================================================
# Builds a Neo4j knowledge graph of Indian financial regulations
# and how they relate: which supersede/amend/reference each other.
#
# WHY THIS MATTERS:
# ChromaDB's semantic search might return an OLD version of a
# rule (e.g. RBI KYC 2016) instead of the current one (2023),
# because they use similar wording. The graph tracks which
# version is CURRENT, so the chatbot can be corrected/enhanced
# to always prefer current regulations.
#
# HOW TO RUN:
#   python ml/build_graph.py
# ============================================================

import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # Registry-sync tests do not need dotenv; runtime graph builds still read os.environ.
    pass

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

# Keep graph IDs and supersession edges in sync with the date-aware registry.
try:
    from ml.regulation_registry import REGULATIONS as REGISTRY, RELATIONSHIPS as REGISTRY_RELATIONSHIPS
except ModuleNotFoundError:
    from regulation_registry import REGULATIONS as REGISTRY, RELATIONSHIPS as REGISTRY_RELATIONSHIPS

REGULATIONS = [
    {
        "id": r.id, "name": r.name, "year": r.year,
        "status": "phased" if r.phased else "registered",
        "family": r.family,
        "effective_from": r.effective_from.isoformat() if r.effective_from else None,
        "repealed_on": r.repealed_on.isoformat() if r.repealed_on else None,
        "scope": r.scope, "phased": r.phased,
    }
    for r in REGISTRY
]

RELATIONSHIPS = [
    (new_id, relation, old_id)
    for new_id, relation, old_id in REGISTRY_RELATIONSHIPS
]


def main():
    from neo4j import GraphDatabase

    if not all([NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD]):
        print("ERROR: NEO4J_URI, NEO4J_USERNAME, or NEO4J_PASSWORD missing from .env")
        return

    print("Connecting to Neo4j...")
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))
    driver.verify_connectivity()
    print("Connected successfully.")

    with driver.session() as session:
        print("Clearing existing graph...")
        session.run("MATCH (n:Regulation) DETACH DELETE n")

        print("Creating regulation nodes...")
        for regulation in REGULATIONS:
            session.run(
                """
                MERGE (r:Regulation {id: $id})
                SET r.name = $name, r.year = $year, r.status = $status,
                    r.family = $family, r.effective_from = $effective_from,
                    r.repealed_on = $repealed_on, r.scope = $scope, r.phased = $phased
                """,
                **regulation,
            )
            print(f"  + {regulation['name']} ({regulation['status']})")

        print("Creating relationships...")
        for from_id, rel_type, to_id in RELATIONSHIPS:
            session.run(
                f"""
                MATCH (a:Regulation {{id: $from_id}}), (b:Regulation {{id: $to_id}})
                MERGE (a)-[:{rel_type}]->(b)
                """,
                from_id=from_id, to_id=to_id,
            )
            print(f"  + {rel_type}: {from_id} -> {to_id}")

        print("\nTesting supersession lookup...")
        result = session.run(
            """
            MATCH (old:Regulation {id: 'rbi_kyc_2016'})<-[:SUPERSEDES]-(current:Regulation)
            RETURN current.id AS current_id
            """
        )
        record = result.single()
        if record:
            print(f"  rbi_kyc_2016 -> current version: {record['current_id']} ✓")
        else:
            print("  WARNING: supersession lookup returned nothing.")

    driver.close()
    print("\nKnowledge graph built successfully!")
    print(f"Nodes: {len(REGULATIONS)}")
    print(f"Relationships: {len(RELATIONSHIPS)}")


def get_current_version(regulation_id: str) -> str:
    """
    Given a regulation id (possibly superseded), return the id of
    the CURRENT version. Used to correct/enhance chatbot answers.
    Returns the same id if it's already current or has no successor.
    """
    from neo4j import GraphDatabase

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))
    with driver.session() as session:
        result = session.run(
            """
            MATCH (old:Regulation {id: $id})
            OPTIONAL MATCH (old)<-[:SUPERSEDES]-(current:Regulation)
            RETURN COALESCE(current.id, old.id) AS current_id
            """,
            id=regulation_id,
        )
        record = result.single()
    driver.close()
    return record["current_id"] if record else regulation_id


if __name__ == "__main__":
    main()
