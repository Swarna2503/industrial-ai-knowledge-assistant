import os
from neo4j import GraphDatabase

async def run(args):
    uri = os.getenv("NEO4J_URI")
    user = os.getenv("NEO4J_USER")
    password = os.getenv("NEO4J_PASSWORD")

    driver = GraphDatabase.driver(uri, auth=(user, password))

    query = """
        MATCH (e {name: $name})-[r]->(n)
        RETURN e.name AS equipment, type(r) AS relation, n.name AS target
    """

    with driver.session() as session:
        records = session.run(query, name=args["equipment_name"])
        result = [
            {"equipment": r["equipment"], "relation": r["relation"], "target": r["target"]}
            for r in records
        ]

    driver.close()
    return result
