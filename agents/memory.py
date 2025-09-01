import os, json, sqlite3
import pandas as pd
import networkx as nx

DATA_DIR = os.path.join(os.path.dirname(__file__), "../data")
#DB_FILE = "memory.db"
DB_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "memory.db")

# Helper to load CSV
def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    path = os.path.abspath(path)  # convert to absolute path for safety
    print(f"[DEBUG] Loading CSV from {path}")
    return pd.read_csv(path)

# Initialize SQLite DB
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    
    # Short-term memory table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS memory_short_term (
        conversation_id TEXT PRIMARY KEY,
        lead_id TEXT,
        last_utterance TEXT,
        active_intent TEXT,
        slots_json TEXT,
        expires_at TEXT
    )
    """)
    
    # Long-term memory table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS memory_long_term (
        lead_id TEXT PRIMARY KEY,
        region TEXT,
        industry TEXT,
        rfm_score REAL,
        preferences_json TEXT,
        last_updated_at TEXT
    )
    """)
    
    # Episodic memory table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS memory_episodic (
        episode_id TEXT PRIMARY KEY,
        scenario TEXT,
        action_sequence_json TEXT,
        outcome_score REAL,
        notes TEXT
    )
    """)
    
    conn.commit()
    conn.close()
    print("[INFO] SQLite DB initialized")

# Load and save memory to SQLite
def save_memory(df, table_name, key_column):
    conn = sqlite3.connect(DB_FILE)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()
    print(f"[INFO] Saved {len(df)} records to {table_name}")

# Load semantic knowledge graph
def load_semantic_graph(csv_file="semantic_kg_triples.csv"):
    df = load_csv(csv_file)
    G = nx.DiGraph()
    for idx, row in df.iterrows():
        G.add_edge(row['subject'], row['object'], predicate=row['predicate'], weight=row.get('weight', 1))
    print(f"[INFO] Semantic graph loaded with {G.number_of_nodes()} nodes and {G.number_of_edges()} edges")
    return G

# Main execution
if __name__ == "__main__":
    init_db()
    
    # Short-term
    df_short = load_csv("memory_short_term.csv")
    save_memory(df_short, "memory_short_term", "conversation_id")
    
    # Long-term
    df_long = load_csv("memory_long_term.csv")
    save_memory(df_long, "memory_long_term", "lead_id")
    
    # Episodic
    df_epi = load_csv("memory_episodic.csv")
    save_memory(df_epi, "memory_episodic", "episode_id")
    
    # Semantic
    semantic_graph = load_semantic_graph()
