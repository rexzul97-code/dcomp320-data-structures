# Mermaid versions of the architecture and flow diagrams

GitHub shows these automatically. The PNG versions used in the report are `diagrams/14_architecture.png` and `diagrams/15_execution_flow.png`.

```mermaid
flowchart TD
    M[main.py - terminal menu] --> R[reporting.py]
    W[app_web.py - web dashboard] --> R
    G[generate_all.py] --> V[visualizations/]
    R --> A1[stack.py]
    R --> A2[tower_of_hanoi.py]
    R --> A3[binary_tree.py]
    R --> A4[huffman_coding.py]
    R --> A5[graph_algorithms.py + graph_data.py]
    R --> V
    T[tests/] --> A1 & A2 & A3 & A4 & A5
```

```mermaid
flowchart TD
    S([Start]) --> B[Show banner and menu]
    B --> C{Choice}
    C -->|1| H[Tower of Hanoi]
    C -->|2| T[Tree traversals]
    C -->|3| F[Huffman coding]
    C -->|4| G1[Graph Figure 1]
    C -->|5| G2[Graph Figure 2]
    C -->|other| E[Show error message] --> B
    H & T & F & G1 & G2 --> O[Validate input, run algorithm, print report, optional PNG] --> B
    C -->|6| X([Exit])
```
