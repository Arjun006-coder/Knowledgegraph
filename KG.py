class Node:
    def __init__(self,name):
        self.name = name
        self.children = []
    def add_edge(self,edge):
        self.children.append(edge)
class Edge:
    def __init__(self , source, target, relation):
        self.source = source
        self.target = target
        self.relation = relation
class KG:
    def __init__(self,name):
        self.name = name
        self.nodes = {}
    def add_node(self,node):
        if node.name not in self.nodes:
            self.nodes[node.name] = node
        return self.nodes[node.name]
    def add_edge(self,source_name,target_name,relation):
        source= self.add_node(Node(source_name))
        target = self.add_node(Node(target_name))
        edge = Edge(source_node,target_node,relation)
        source_node.add_edge(edge)
    def display(self):
        for node in self.nodes.values():
            print(f"Node: {node_name}")
            for edge in node.edges:
                print(f"{edge.source.name} -[{edge.relation}]-> {edge.target.name}")
if __name__ == "__main__":
    graph =KG("Family Tree")
    graph.add_edge("A","B","id father of")
    graph.add_edge("B","C","is sibling of")
    graph.add_edge("A","C","is father of")
    graph.add_edge("A","D","is partner of")
    graph.add_edge("D","B","is mother of")
    graph.add_edge("D","C","is mother of")
    graph.display()
    print("/nQueries:")
    print("Is A father of B?", graph.check_relation("A","B","is father of"))   
    print("Is B sibling of C?", graph.check_relation("B","C","is sibling of"))
    print("Is D mother of A?", graph.check_relation("D","A","is mother of"))